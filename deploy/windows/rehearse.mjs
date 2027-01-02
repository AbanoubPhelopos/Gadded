// Use only with the disposable Windows rehearsal project.
import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { randomUUID } from 'node:crypto'

const base = 'http://127.0.0.1:8090'
const project = 'gadded-rehearsal'
const docker = (...args) => execFileSync('docker', args, { encoding: 'utf8' }).trim()
const ids = docker('ps', '-q', '--filter', 'label=com.docker.compose.project=' + project).split('\n')
assert.equal(ids.length, 3, 'Start the rehearsal project first')
const containers = JSON.parse(docker('inspect', ...ids))
const frontend = containers.find(c => c.Config.Labels['com.docker.compose.service'] === 'frontend')
assert.deepEqual(frontend.NetworkSettings.Ports['80/tcp'], [{ HostIp: '127.0.0.1', HostPort: '8090' }])
for (const container of containers) {
  if (container !== frontend) assert.equal(Object.keys(container.HostConfig.PortBindings ?? {}).length, 0)
}

async function request(path, cookie, body, status = 200) {
  const headers = cookie ? { Cookie: cookie } : {}
  if (body && !(body instanceof FormData)) {
    headers['Content-Type'] = 'application/json'
    body = JSON.stringify(body)
  }
  const response = await fetch(base + '/api/' + path, { method: body ? 'POST' : 'GET', headers, body })
  assert.equal(response.status, status, path)
  return response
}

const account = () => ({ email: randomUUID() + '@example.com', password: randomUUID() })
async function session(credentials, login = false) {
  const response = await request(login ? 'auth/login' : 'auth/register', null, credentials, login ? 200 : 201)
  const cookie = response.headers.get('set-cookie')
  assert.ok(/; secure\b/i.test(cookie) && /; httponly\b/i.test(cookie), 'Expected a secure session')
  return cookie.split(';')[0]
}

const owner = account()
const cookie = await session(owner)
const form = new FormData()
const rows = Array.from({ length: 12 }, (_, i) => [i + 1, 101000 + i * 1000].join(','))
form.append('file', new Blob([['month,kwh', ...rows].join('\n')], { type: 'text/csv' }), 'demo.csv')
const upload = await (await request('consumption-files', cookie, form, 201)).json()
const assessment = await (await request('defaults', cookie)).json()
assessment.factory.monthlyConsumptionKwh = upload.monthlyConsumptionKwh
const saved = await (await request('assessments', cookie, {
  assessment, consumptionFileId: upload.fileId, runLlm: false,
}, 201)).json()
const path = 'assessments/' + saved.assessmentId
const pdf = path + '/report.pdf'
const first = Buffer.from(await (await request(pdf, cookie)).arrayBuffer())
assert.equal(first.subarray(0, 4).toString(), '%PDF')
const other = await session(account())
await request(path, other, null, 404)
await request(pdf, other, null, 404)
docker('restart', ...ids)
for (let attempt = 0; attempt < 90; attempt++) {
  if (docker('inspect', '--format', '{{.State.Health.Status}}', ...ids).split('\n').every(s => s.trim() === 'healthy')) break
  await new Promise(resolve => setTimeout(resolve, 2000))
}
const reopened = await session(owner, true)
assert.deepEqual((await (await request(path, reopened)).json()).result, saved.result)
assert.deepEqual(Buffer.from(await (await request(pdf, reopened)).arrayBuffer()), first)
console.log('CSV, secure session, isolation, restart, saved assessment and PDF checks passed.')
