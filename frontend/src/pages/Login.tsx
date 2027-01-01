import { useState, type FormEvent } from 'react'
import { Zap } from 'lucide-react'
import { t, useLocale } from '../state/locale'
import { useStore } from '../state/store'

export default function Login() {
  const {signIn} = useStore(); const {locale, setLocale} = useLocale()
  const [action, setAction] = useState<'login' | 'register'>('login')
  const [email, setEmail] = useState(''); const [password, setPassword] = useState('')
  const [busy, setBusy] = useState(false); const [error, setError] = useState<string | null>(null)
  const registering = action === 'register'
  const submit = async (e: FormEvent) => {
    e.preventDefault(); setBusy(true); setError(null)
    try {await signIn(action, email, password)}
    catch (e) {setError(t(e instanceof Error ? e.message : 'Could not connect to the API.')); setBusy(false)}
  }
  return <main className="login-page"><form className="panel login-card" onSubmit={submit}>
    <div className="login-brand"><span className="brand-symbol"><Zap size={23} fill="currentColor"/></span><strong>Gadded · جدد</strong></div>
    <h1>{registering ? t('Create your account') : t('Sign in')}</h1>
    <p className="muted">{t('Your projects and reports are private to your account.')}</p>
    <label className="field">{t('Email')}<input type="email" autoComplete="email" required maxLength={254} value={email} onChange={e => setEmail(e.target.value)}/></label>
    <label className="field">{t('Password')}<input type="password" autoComplete={registering ? 'new-password' : 'current-password'} required minLength={8} maxLength={128} value={password} onChange={e => setPassword(e.target.value)}/></label>
    {registering && <small className="muted">{t('Use at least 8 characters.')}</small>}
    {error && <p className="form-error" role="alert">{error}</p>}
    <button className="button primary" disabled={busy}>{registering ? t('Create account') : t('Sign in')}</button>
    <button type="button" className="text-link" onClick={() => {setAction(registering ? 'login' : 'register'); setError(null)}}>{registering ? t('I already have an account') : t('Create a new account')}</button>
    <label className="locale-picker"><span className="sr-only">{t('Language & region')}</span><select aria-label={t('Language & region')} value={locale} onChange={e => setLocale(e.target.value as 'en-GB' | 'ar-EG')}><option value="en-GB">English (UK)</option><option value="ar-EG">العربية (مصر)</option></select></label>
  </form></main>
}
