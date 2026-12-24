import React,{useState,useEffect} from 'react'
import {onAuthStateChanged,signInWithEmailAndPassword,signInWithPopup,sendPasswordResetEmail,sendEmailVerification, type User} from 'firebase/auth'
import {auth,googleProvider} from './firebase'
import {Anchor,ArrowRight,ShieldCheck,Boxes,ChartNoAxesCombined,Sun,Moon} from 'lucide-react'
import {api,signOutWorkspace} from './api'
import './auth.css'
import './login-hero-final.css'
import cargoHeroUrl from './assets/cargo-login-hero-live.html?url'
export default function Auth({children}:{children:React.ReactNode}){
 const [user,setUser]=useState<User|null>(null),[loading,setLoading]=useState(true),[allowed,setAllowed]=useState(false),[busy,setBusy]=useState(false),[email,setEmail]=useState(''),[password,setPassword]=useState(''),[error,setError]=useState(''),[message,setMessage]=useState('')
 const readTheme=() => localStorage.getItem('cargo-theme-gold')==='light'?'light':'dark'
 const [loginTheme,setLoginTheme]=useState<'dark'|'light'>(()=>readTheme())
 useEffect(()=>{if(!allowed)setLoginTheme(readTheme())},[allowed])
 function toggleLoginTheme(){
   const next=loginTheme==='dark'?'light':'dark'
   localStorage.setItem('cargo-theme-gold',next)
   setLoginTheme(next)
 }
 async function check(u:User){setLoading(true);setAllowed(false);setError('');try{await u.reload();await u.getIdToken(true);if(!u.emailVerified)throw Error('Verify your email before accessing the workspace.');await api('/me');setAllowed(true)}catch(e:any){setError(e.message)}finally{setLoading(false)}}
 useEffect(()=>onAuthStateChanged(auth,u=>{setUser(u);setAllowed(false);if(u)void check(u);else setLoading(false)}),[])
 async function run(action:()=>Promise<unknown>){setBusy(true);setError('');setMessage('');try{await action()}catch(e:any){setError(e.message||'Unable to sign in.')}finally{setBusy(false)}}
 if(loading)return <div className="auth-loading">Connecting securely to Cargo AI…</div>
 if(user&&allowed)return <React.Fragment key={user.uid}>{children}</React.Fragment>
 return <div className="login-layout cargo-login-final" data-login-theme={loginTheme}><aside className="login-visual">
    <div className="cargo-hero-brand"><Anchor size={29}/> <span>Cargo AI</span></div>
    <div className="cargo-hero-copy"><h1>Logistics, in focus.</h1><p>Investigate shipment risk. Coordinate better decisions.</p></div>
    <div className="cargo-hero-stage"><iframe className="cargo-hero-iframe" src={cargoHeroUrl} title="Interactive simulated 3D logistics scene" sandbox="allow-scripts" loading="eager"/></div>
    <div className="login-footer">Internal employee workspace</div>
  </aside><main className="login-main"><button type="button" className="cargo-login-theme-toggle" aria-label={loginTheme==='dark'?'Switch to light appearance':'Switch to dark appearance'} onClick={toggleLoginTheme}>{loginTheme==='dark'?<Sun size={17}/>:<Moon size={17}/>}<span>{loginTheme==='dark'?'Light mode':'Dark mode'}</span></button><div className="login-form"><div className="login-brand mobile-brand"><Anchor/> Cargo AI</div><div className="cargo-access-icon" aria-hidden="true"><ShieldCheck size={28}/></div><h2>{user?'Workspace access':'Welcome back'}</h2><p>{user?user.email:'Sign in to your Cargo AI workspace.'}</p>
 {error&&<div role="alert" className="auth-error">{error}</div>}{message&&<div className="auth-success">{message}</div>}
 {user?<><button className="auth-primary" disabled={busy} onClick={()=>check(user)}>Check access again</button>{!user.emailVerified&&<button className="auth-google" disabled={busy} onClick={()=>run(async()=>{await sendEmailVerification(user);setMessage('Verification email sent. Open it, then check access again.')})}>Send verification email</button>}<button className="auth-google" onClick={()=>run(signOutWorkspace)}>Sign out</button></>:<>
 <form onSubmit={e=>{e.preventDefault();run(()=>signInWithEmailAndPassword(auth,email.trim(),password))}}><label htmlFor="email">Work email</label><input id="email" type="email" autoComplete="username" value={email} onChange={e=>setEmail(e.target.value)} required placeholder="you@company.com"/><label htmlFor="password">Password</label><input id="password" type="password" autoComplete="current-password" value={password} onChange={e=>setPassword(e.target.value)} required placeholder="Enter password"/><button type="button" className="auth-link" disabled={busy} onClick={()=>{if(!email.trim()){setError('Enter your email first.');return}run(async()=>{await sendPasswordResetEmail(auth,email.trim());setMessage('If your account exists, reset instructions will be sent.')})}}>Forgot password?</button><button className="auth-primary" disabled={busy} type="submit">{busy?'Signing in…':'Sign in'} <ArrowRight size={17}/></button></form><div className="auth-divider"><span>or</span></div><button className="auth-google" disabled={busy} onClick={()=>run(()=>signInWithPopup(auth,googleProvider))}><span className="cargo-google-mark" aria-hidden="true">G</span>Continue with Google</button></>}
 <div className="login-policy"><ShieldCheck size={17}/><span>Invitation-only access. Contact your administrator to request access.</span></div></div></main></div>
}
