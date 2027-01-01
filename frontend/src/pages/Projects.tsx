import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { FolderOpen, Plus } from 'lucide-react'
import { Badge, Panel } from '../components/ui'
import { compact, dateTime, number } from '../lib/format'
import { t } from '../state/locale'
import { useStore } from '../state/store'
import type { RunSummary } from '../data/types'

const rows: [string, (r: RunSummary) => string][] = [
  ['Recommended capacity', r => `${number(r.capacityKw)} kWp`],
  ['Annual solar generation', r => `${compact(r.annualGenerationKwh / 1000)} MWh`],
  ['Year-one net savings', r => `${compact(r.yearOneSavingsEgp)} ${t('EGP')}`],
  ['NPV range (P10–P90)', r => `${compact(r.npvP10Egp)} – ${compact(r.npvP90Egp)} ${t('EGP')}`],
  ['Median NPV', r => `${compact(r.npvP50Egp)} ${t('EGP')}`],
  ['Median payback', r => r.paybackP50Years == null ? t('Not recovered') : `${number(r.paybackP50Years, 1)} ${t('years')}`],
]

export default function Projects() {
  const {projects, reopen, newAssessment} = useStore(); const navigate = useNavigate()
  const [chosen, setChosen] = useState<string[]>([])
  const open = async (id: string) => {if (await reopen(id)) navigate('/')}
  const toggle = (id: string) => setChosen(ids => ids.includes(id) ? ids.filter(x => x !== id) : [...ids, id].slice(-2))
  const compared = projects.flatMap(p => p.assessments.map(run => ({run, name: p.name}))).filter(({run}) => chosen.includes(run.id))
  if (!projects.length) return <div className="panel empty-state"><span className="empty-icon"><FolderOpen size={29}/></span><h3>{t('No saved projects yet')}</h3><p>{t('Every assessment you run is saved here with its report.')}</p><button className="button primary" onClick={newAssessment}><Plus size={15}/>{t('New assessment')}</button></div>
  return <div className="space-y-5">
    {compared.length === 2 && <Panel title={t('Compare two assessments')}><div className="table-scroll"><table>
      <thead><tr><th>{t('Result')}</th>{compared.map(({run, name}) => <th key={run.id}>{name}<br/><small>{dateTime(run.generatedAt)}</small></th>)}</tr></thead>
      <tbody><tr><td>{t('Feasibility')}</td>{compared.map(({run}) => <td key={run.id}><Badge status={run.status}/></td>)}</tr>
        {rows.map(([label, show]) => <tr key={label}><td>{t(label)}</td>{compared.map(({run}) => <td key={run.id}>{show(run)}</td>)}</tr>)}</tbody>
    </table></div></Panel>}
    <p className="muted small">{t('Select two assessments to compare them.')}</p>
    {projects.map(project => <Panel key={project.id} title={project.name}><div className="table-scroll"><table>
      <thead><tr><th>{t('Compare')}</th><th>{t('Generated')}</th><th>{t('Feasibility')}</th><th>{t('Recommended capacity')}</th><th><span className="sr-only">{t('Open')}</span></th></tr></thead>
      <tbody>{project.assessments.map(run => <tr key={run.id}>
        <td><input type="checkbox" aria-label={`${t('Compare')} ${project.name} ${dateTime(run.generatedAt)}`} checked={chosen.includes(run.id)} onChange={() => toggle(run.id)}/></td>
        <td>{dateTime(run.generatedAt)}</td><td><Badge status={run.status}/></td><td>{number(run.capacityKw)} kWp</td>
        <td><button className="button secondary" onClick={() => void open(run.id)}>{t('Open')}</button></td>
      </tr>)}</tbody></table></div></Panel>)}
  </div>
}
