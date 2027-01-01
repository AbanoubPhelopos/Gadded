import { t } from './locale'
import { createContext, useCallback, useContext, useEffect, useRef, useState, type ReactNode } from 'react'
import { ApiError, assess, authenticate, explain, getJson } from '../lib/api'
import type { AssessmentInput, AssessmentResponse, Metadata, Project } from '../data/types'

const message = (e: unknown, fallback: string) => e instanceof Error ? e.message : t(fallback)

function useAssessmentState() {
  const [user, setUser] = useState<string | null>(null)
  const [ready, setReady] = useState(false)
  const [projects, setProjects] = useState<Project[]>([])
  const [input, setInput] = useState<AssessmentInput | null>(null)
  const [golden, setGolden] = useState<AssessmentInput | null>(null)
  const [data, setData] = useState<AssessmentResponse | null>(null)
  const [metadata, setMetadata] = useState<Metadata | null>(null)
  const [consumptionFileId, setConsumptionFileId] = useState<string | null>(null)
  const [projectId, setProjectId] = useState<string | null>(null)
  const [loading, setLoading] = useState(false)
  const [explaining, setExplaining] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [intakeOpen, setIntakeOpen] = useState(false)
  const [sourcesOpen, setSourcesOpen] = useState(false)
  const running = useRef(false)

  const reset = useCallback(() => {
    setUser(null); setProjects([]); setData(null); setProjectId(null); setConsumptionFileId(null)
    setIntakeOpen(false); setSourcesOpen(false); setError(null)
  }, [])
  const fail = useCallback((e: unknown, fallback: string) => {
    if (e instanceof ApiError && e.status === 401) reset()
    else setError(message(e, fallback))
  }, [reset])
  const loadProjects = useCallback(async () => {setProjects(await getJson<Project[]>('/api/projects'))}, [])
  const openWorkspace = useCallback(async () => {
    const [defaults, meta] = await Promise.all([getJson<AssessmentInput>('/api/defaults'), getJson<Metadata>('/api/metadata')])
    setInput(defaults); setGolden(defaults); setMetadata(meta)
    await loadProjects()
  }, [loadProjects])

  useEffect(() => {
    getJson<{email: string}>('/api/auth/me')
      .then(async ({email}) => {setUser(email); await openWorkspace()})
      .catch(e => {if (!(e instanceof ApiError && e.status === 401)) setError(message(e, 'Could not connect to the API.'))})
      .finally(() => setReady(true))
  }, [openWorkspace])

  const signIn = async (action: 'login' | 'register', email: string, password: string) => {
    const account = await authenticate(action, email, password)
    setUser(account.email); setError(null)
    try {await openWorkspace()} catch (e) {fail(e, 'Could not connect to the API.')}
  }
  const signOut = async () => {
    try {await fetch('/api/auth/logout', {method: 'POST'})} finally {reset()}
  }
  const newAssessment = () => {
    setProjectId(null); setConsumptionFileId(null); setInput(golden); setIntakeOpen(true)
  }
  const run = async (values: AssessmentInput, runLlm = false) => {
    if (running.current) return false
    running.current = true; setLoading(true); setError(null); setIntakeOpen(false)
    try {
      const saved = await assess(values, {runLlm, projectId, consumptionFileId})
      setData(saved); setInput(saved.input); setProjectId(saved.projectId); setConsumptionFileId(null)
      await loadProjects()
      return true
    } catch (e) {fail(e, 'Assessment failed. Please retry.'); return false}
    finally {setLoading(false); running.current = false}
  }
  const reopen = async (assessmentId: string) => {
    setLoading(true); setError(null)
    try {
      const saved = await getJson<AssessmentResponse>(`/api/assessments/${assessmentId}`)
      setData(saved); setInput(saved.input); setProjectId(saved.projectId); setConsumptionFileId(null)
      return true
    } catch (e) {fail(e, 'Could not open this assessment.'); return false}
    finally {setLoading(false)}
  }
  const requestExplanation = async () => {
    if (!data) return
    const {assessmentId} = data
    setExplaining(true); setError(null)
    try {
      const explanation = await explain(assessmentId)
      setData(current => current?.assessmentId === assessmentId ? {...current, explanation} : current)
    } catch (e) {fail(e, 'The AI explanation is unavailable right now. Your assessment is not affected.')}
    finally {setExplaining(false)}
  }
  const dirty = !!(data && input && JSON.stringify(input) !== JSON.stringify(data.input))
  return {user, ready, projects, input, setInput, golden, data, metadata, loading, explaining, error, intakeOpen, setIntakeOpen,
    sourcesOpen, setSourcesOpen, setConsumptionFileId, signIn, signOut, newAssessment, run, reopen, requestExplanation, dirty}
}
export type Store = ReturnType<typeof useAssessmentState>
export const AssessmentContext = createContext<Store | null>(null)
export function StoreProvider({children}: {children: ReactNode}) {
  const state = useAssessmentState()
  return <AssessmentContext.Provider value={state}>{children}</AssessmentContext.Provider>
}
export function useStore() {
  const state = useContext(AssessmentContext)
  if (!state) throw new Error('Assessment store must be inside StoreProvider')
  return state
}
