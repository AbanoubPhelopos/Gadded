import type { AssessmentInput, AssessmentResponse, Explanation } from '../data/types'

export class ApiError extends Error {
  constructor(message: string, readonly status: number) {super(message)}
}

export async function getJson<T>(path: string, options?: RequestInit): Promise<T> {
  const response = await fetch(path, options)
  if (!response.ok) {
    const body = await response.json().catch(() => null)
    const detail = body?.detail
    throw new ApiError(typeof detail === 'string' ? detail : Array.isArray(detail)
      ? detail.map((e: {loc: string[]; msg: string}) => `${e.loc.slice(1).join('.')}: ${e.msg}`).join('; ')
      : `Unable to reach the assessment service (${response.status}). Please retry.`, response.status)
  }
  return response.json() as Promise<T>
}

const postJson = <T,>(path: string, body: unknown) => getJson<T>(path, {
  method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(body),
})

export interface RunOptions {runLlm?: boolean; projectId?: string | null; consumptionFileId?: string | null}
export const assess = (assessment: AssessmentInput, options: RunOptions) =>
  postJson<AssessmentResponse>('/api/assessments', {assessment, ...options})
export const authenticate = (action: 'login' | 'register', email: string, password: string) =>
  postJson<{email: string}>(`/api/auth/${action}`, {email, password})
export const explain = (assessmentId: string) =>
  getJson<Explanation>(`/api/assessments/${assessmentId}/explanation`, {method: 'POST'})
export const reportUrl = (assessmentId: string) => `/api/assessments/${assessmentId}/report.pdf`
export function uploadConsumption(file: File) {
  const body = new FormData(); body.append('file', file)
  return getJson<{fileId: string; monthlyConsumptionKwh: number[]}>('/api/consumption-files', {method: 'POST', body})
}

export function safeUrl(value?: string | null): string | undefined {
  if (!value) return undefined
  try { const url = new URL(value); return ['https:', 'http:'].includes(url.protocol) ? url.href : undefined } catch { return undefined }
}
