import { t, useLocale } from '../state/locale'
import { ArrowDownToLine, FileText, Sparkles } from 'lucide-react'
import { useStore } from '../state/store'
import { Badge, Note, Panel } from '../components/ui'
import { reportUrl } from '../lib/api'
import { dateTime, number } from '../lib/format'
import type { ExplanationText } from '../data/types'

function Explanation({text, language}: {text: ExplanationText; language: 'en' | 'ar'}) {
  return <article className="explanation" lang={language} dir={language === 'ar' ? 'rtl' : 'ltr'}>
    <h3>{language === 'ar' ? 'العربية' : 'English'}</h3>
    <p>{text.summary}</p><p>{text.constraints}</p>
    <ul>{text.nextSteps.map((step, i) => <li key={i}>{step}</li>)}</ul>
  </article>
}

export default function Report() {
  const {data, metadata, explaining, requestExplanation} = useStore(); const {locale} = useLocale()
  if (!data) return null
  const languages = locale === 'ar-EG' ? ['ar', 'en'] as const : ['en', 'ar'] as const
  return <div className="space-y-5">
    <Panel title={t('AI explanation')} eyebrow={t('ARABIC AND ENGLISH')}>
      {data.explanation ? <><div className="two-col">{languages.map(l => <Explanation key={l} language={l} text={data.explanation![l]}/>)}</div><p className="muted small">{t('Written by {model} from this assessment and its citations. It does not decide any number or status.', {model: data.explanation.model})}</p></>
        : <><p>{t('Get a short summary, the cited regulatory conditions, and next steps in both languages.')}</p>
          <button className="button primary" disabled={explaining || !metadata?.explanationAvailable} onClick={() => void requestExplanation()}><Sparkles size={15}/>{explaining ? t('Writing the explanation…') : t('Explain this assessment')}</button>
          {!metadata?.explanationAvailable && <p className="muted small">{t('The AI explanation is not configured on this server.')}</p>}</>}
    </Panel>
    <div className="report-cover"><div className="report-mark"><FileText size={36}/></div><p className="eyebrow">{t("YOUR DECISION, DOCUMENTED")}</p><h2>{t("A complete picture.")}<br/>{t("Ready to take forward.")}</h2><p>{t("Technical sizing, financial ranges, site findings, regulatory evidence, and model versions — together in one self-contained report.")}</p><a className="button primary" href={reportUrl(data.assessmentId)} download><ArrowDownToLine size={16}/>{t("Download assessment · PDF")}</a><small>{t('The report is in English and is saved with this assessment.')}</small></div>
    <Panel title={t("Inside your assessment")} eyebrow={t("BUILT FROM THIS RUN")}><dl className="detail-list"><div><dt>{t("Project")}</dt><dd>{data.input.projectName}</dd></div><div><dt>{t("Feasibility")}</dt><dd><Badge status={data.result.status}/></dd></div><div><dt>{t("Recommended capacity")}</dt><dd>{number(data.result.technical.recommendedCapacityKw)} {t(" kWp")}</dd></div><div><dt>{t("Risk simulation")}</dt><dd>{number(data.result.risk.runCount)} {t(" runs")}</dd></div><div><dt>{t("Regulatory findings")}</dt><dd>{data.result.regulatoryFindings.length} {t(" with evidence details")}</dd></div><div><dt>{t("Generated")}</dt><dd>{dateTime(data.generatedAt)}</dd></div></dl></Panel>
    <Note warning><strong>{t("What to verify before investing")}</strong> {t("Obtain a structural roof survey, measured load study, grid-capacity confirmation, current authority guidance, EPC quotes, and financing approval. Regulatory material includes paraphrased summaries; some assumptions are market ranges or proxies. Synthetic training profiles are not measured Egyptian factory data.")}</Note>
  </div>
}
