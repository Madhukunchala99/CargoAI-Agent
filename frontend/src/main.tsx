import React,{useState,useEffect,useRef} from 'react'
import Auth from './Auth'
import QuickAssistant from './QuickAssistant'
import ReviewPacket from './ReviewPacket'
import {useApprovalAlerts,type ApprovalAlerts} from './approval-alerts'
import UserManagement from './UserManagement'
import {Users, MoreHorizontal, Pin, Archive, Trash2, Pencil, Moon, Sun, LogOut, ArrowDown, Globe2, SlidersHorizontal, Printer, Bell} from 'lucide-react'
import {Intelligence,Scenario,AccessManagement} from './Workspace'
import {signOutWorkspace,downloadFile} from './api'
import {createRoot} from 'react-dom/client'
import {Anchor,MessageSquare,LayoutDashboard,ClipboardList,ShieldCheck,Plus,ArrowUp,Menu,X,Copy,Download,ChevronRight,Search,AlertTriangle,CheckCircle2,Clock,Ship,Package,Wallet,Activity,ArrowRight,RefreshCw,PanelLeft,Check,Info} from 'lucide-react'
import Markdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import {BarChart,Bar,XAxis,YAxis,Tooltip,ResponsiveContainer,CartesianGrid,PieChart,Pie,Cell,LineChart,Line} from 'recharts'
import {api,stream,download} from './api'
import './style.css'
import './operations.css'
import './floating-agent.css'
import './cargo-gold-theme.css'
import './submission-polish.css'
import './alerts-robot.css'
type Profile = {
  uid: string
  email: string
  name: string | null
  role: 'admin' | 'manager' | 'analyst' | 'viewer'
  email_verified: boolean
}
type Page='assistant'|'dashboard'|'investigations'|'approvals'|'users'|'intelligence'|'scenario'
type Msg={role:string,content:string,id?:string}
type Thread={id:string,title:string,updated_at:string,pinned?:boolean,archived?:boolean}
type Event={stage:string,detail:string,ok?:boolean,attempts?:number,ms?:number,evidence?:string[],flags?:string[]}
type Investigation={id:string,thread_id:string,objective:string,status:string,report:string,trace:string,created_at:string}
type Approval = {
  id: string
  investigation_id: string
  thread_id?: string
  status: string
  payload: any
  reviewer: string | null
  reason: string | null
  created_at: string
  own_request: boolean
  can_review: boolean
}
const pages=[{id:'assistant',label:'Cargo AI Agent',icon:Activity},{id:'dashboard',label:'Dashboard',icon:LayoutDashboard},{id:'investigations',label:'Investigations',icon:ClipboardList},{id:'approvals',label:'Approvals',icon:ShieldCheck},{id:'intelligence',label:'Intelligence',icon:Globe2},{id:'scenario',label:'Scenario Planner',icon:SlidersHorizontal},{id:'users',label:'User Management',icon:Users}] as const
const suggestions=[{icon:Ship,title:'Investigate a shipment',prompt:'Investigate why SHP0001 is delayed and assess the evidence.'},{icon:Activity,title:'Prioritize at-risk shipments',prompt:'Prioritize SHP0001 through SHP0005 with two expedite slots and two coordinators.'},{icon:Package,title:'Identify stock-out risks',prompt:'Check stock cover and alternative sourcing for SHP0001.'},{icon:Wallet,title:'Plan within a budget',prompt:'Create a mitigation shortlist for Hub W within ₹5,00,000 with two expedite slots.'}]
const number=(n:any)=>n===null||n===undefined?'—':new Intl.NumberFormat('en-IN',{maximumFractionDigits:1}).format(n)
const currency=(n:any)=>n===null||n===undefined?'—':'₹'+number(n)
const nice=(s:string)=>s.replaceAll('_',' ')
const date=(s:string)=>new Date(s).toLocaleString('en-IN',{dateStyle:'medium',timeStyle:'short'})
const riskColors:Record<string,string>={Critical:'#be3f52',High:'#e18b3d',Medium:'#e7bc53',Low:'#3ba896',Unknown:'#a8b4bf'}
function Status({value}:{value:string}){return <span className={'status '+(value==='completed'||value==='approved'||value==='Delivered'?'good':value==='interrupted'||value==='rejected'||value==='Delayed'?'bad':'neutral')}>{nice(value)}</span>}
function Loader(){return <div className="loader"><span/>Loading operational records…</div>}
function ErrorBox({message,onRetry}:{message:string,onRetry?:()=>void}){return <div className="error"><AlertTriangle size={17}/><span>{message}</span>{onRetry&&<button onClick={onRetry}>Retry</button>}</div>}
function Report({text}:{text:string}){const [copied,setCopied]=useState(false);return <div className="answer"><div className="assistant-label"><span className="bot-mark"><Anchor size={17}/></span><b>Cargo AI Agent</b></div><div className="markdown"><Markdown remarkPlugins={[remarkGfm]}>{text}</Markdown></div><div className="message-actions"><button aria-label="Copy report" onClick={async()=>{try{await navigator.clipboard.writeText(text);setCopied(true);setTimeout(()=>setCopied(false),1600)}catch{download(text,'cargo-report.md')}}}>{copied?<Check size={15}/>:<Copy size={15}/>} {copied?'Copied':'Copy'}</button><button onClick={()=>download(text,'cargo-report.md')}><Download size={15}/> Markdown</button><button onClick={e=>{const node=e.currentTarget.closest('.answer');if(!node)return;const printable=node.querySelector('.markdown');if(!printable)return;const w=window.open('','_blank');if(!w)return;w.document.title='Cargo AI report';const style=w.document.createElement('style');style.textContent='body{font:14px system-ui;margin:30px;color:#162836}table{border-collapse:collapse;width:100%;font-size:11px}th,td{border:1px solid #ccc;padding:6px;overflow-wrap:anywhere}h1,h2{break-after:avoid}';w.document.head.append(style);w.document.body.append(printable.cloneNode(true));w.print()}}><Printer size={15}/> Print / PDF</button></div></div>}
function Progress({events,busy}:{events:Event[],busy:boolean}){return <details className="trace" open={busy||undefined}><summary><span>{busy?<span className="spinner"/>:<CheckCircle2 size={17}/>} Investigation activity <small>{events.length} events</small></span></summary><div className="trace-body">{events.map((e,i)=><div key={i} className="trace-line">{e.ok===false?<AlertTriangle size={15}/>:<CheckCircle2 size={15}/>}<div>{nice(e.detail)} <small>{e.ms!==undefined?e.ms+' ms · ':''}{e.attempts?e.attempts+' attempt(s)':''}</small>{e.flags?.length? <ul>{e.flags.map(f=><li key={f}>{f}</li>)}</ul>:null}{e.evidence?.length?<details><summary>Evidence IDs ({e.evidence.length})</summary><small>{e.evidence.join(' · ')}</small></details>:null}</div></div>)}</div></details>}
function App(){
  const [profile,setProfile]=useState<Profile>()
  const [profileError,setProfileError]=useState('')
  const isAdmin=profile?.role==='admin'
  const canInvestigate=!!profile &&
    ['admin','manager','analyst'].includes(profile.role)
  const canApprove=!!profile &&
    ['admin','manager'].includes(profile.role)

  const [page,setPage]=useState<Page>('assistant'),[mobile,setMobile]=useState(false),[threads,setThreads]=useState<Thread[]>([]),[thread,setThread]=useState<string>(),[messages,setMessages]=useState<Msg[]>([]),[input,setInput]=useState(''),[events,setEvents]=useState<Event[]>([]),[busy,setBusy]=useState(false),[error,setError]=useState(''),[health,setHealth]=useState<any>(),[pending,setPending]=useState(false),[draft,setDraft]=useState(false),[reload,setReload]=useState(0)
  const approvalAlerts=useApprovalAlerts<Approval>(profile?.uid,reload)
  const approvalCount=approvalAlerts.unreadCount
  useEffect(()=>{
    setProfileError('')
    api<Profile>('/me')
      .then(setProfile)
      .catch(e=>{
        setProfile(undefined)
        setProfileError(e.message)
      })
  },[reload])
  useEffect(()=>{
    if(page==='users'&&!isAdmin){
      setPage('assistant')
    }
  },[page,isAdmin])

  const bottom=useRef<HTMLDivElement>(null),scroll=useRef<HTMLDivElement>(null),follow=useRef(true)
  const [atBottom,setAtBottom]=useState(true),[collapsed,setCollapsed]=useState(false),[theme,setTheme]=useState(localStorage.getItem('cargo-theme-gold')||'dark'),[historySearch,setHistorySearch]=useState(''),[showArchive,setShowArchive]=useState(false),[menuThread,setMenuThread]=useState<string>(),[accountOpen,setAccountOpen]=useState(false)
  useEffect(()=>{document.documentElement.dataset.theme=theme;localStorage.setItem('cargo-theme-gold',theme)},[theme])
  const onScroll=()=>{const el=scroll.current;if(!el)return;follow.current=el.scrollHeight-el.scrollTop-el.clientHeight<100;setAtBottom(follow.current)}
  const jump=()=>{follow.current=true;setAtBottom(true);bottom.current?.scrollIntoView({behavior:'smooth',block:'end'})}
  async function editHistory(t:Thread,action:string){
    setMenuThread(undefined)
    try{
      if(action==='delete'){if(!confirm('Delete this conversation from chat history? Investigation and audit records are retained.'))return;await api('/conversations/'+t.id,{method:'DELETE'});if(thread===t.id)fresh()}
      else{let body:any;if(action==='rename'){const title=prompt('Conversation name',t.title);if(!title?.trim())return;body={title:title.trim()}}else body=action==='pin'?{pinned:!t.pinned}:{archived:!t.archived};await api('/conversations/'+t.id,{method:'PATCH',body:JSON.stringify(body)})}
      await refreshThreads()
    }catch(e:any){setError(e.message);setPage('assistant')}
  }
  const refreshThreads=()=>api<Thread[]>('/conversations').then(setThreads).catch(e=>setError(e.message))
  useEffect(()=>{fetch('/api/health').then(r=>r.json()).then(setHealth).catch(()=>setHealth({database:false}));refreshThreads()},[reload])
  useEffect(()=>{if(follow.current)bottom.current?.scrollIntoView({behavior:busy?'instant':'smooth',block:'end'})},[messages,events,busy,page])
  const navigate=(p:Page)=>{
    if(p==='users'&&!isAdmin)return
    setPage(p)
    setMobile(false)
    setError('')
  }
  const fresh=()=>{if(busy||!canInvestigate)return;follow.current=true;setAtBottom(true);setThread(undefined);setMessages([]);setEvents([]);setPending(false);setDraft(false);setInput('');navigate('assistant')}
  async function selectThread(id:string){if(busy)return;follow.current=true;setAtBottom(true);try{const m=await api<Msg[]>('/conversations/'+id+'/messages');setThread(id);setMessages(m);setEvents([]);setInput('');setPending(false);setDraft(false);navigate('assistant')}catch(e:any){setError(e.message)}}
  async function send(text:string,forceNew=false){
    if(!text.trim()||busy||!canInvestigate)return
    follow.current=true;setAtBottom(true);const tid=forceNew?undefined:thread;setPage('assistant');setError('');setPending(false);setDraft(false);setBusy(true);setEvents([]);setInput('');setMessages(m=>[...(forceNew?[]:m),{role:'user',content:text.trim()}])
    try{await stream('/chat',{message:text.trim(),thread_id:tid??null},(kind,data)=>{
      if(kind==='progress')setEvents(e=>[...e,data])
      if(kind==='result'){setThread(data.thread_id);setMessages(m=>[...m,{role:'assistant',content:data.text}]);setPending(data.status==='awaiting_approval');setDraft(data.status==='awaiting_confirmation')}
      if(kind==='error')setError(data.message)
    })}catch(e:any){setError(e.message)}finally{setBusy(false);refreshThreads();setReload(r=>r+1)}
  }
  async function resume(inv:Investigation){if(busy||!canInvestigate)return;setBusy(true);setPage('assistant');setThread(inv.thread_id);setError('');setEvents([]);setMessages([{role:'user',content:inv.objective}]);try{await stream('/resume',{investigation_id:inv.id},(kind,data)=>{if(kind==='progress')setEvents(e=>[...e,data]);if(kind==='result'){setMessages(m=>[...m,{role:'assistant',content:data.text}]);setPending(data.status==='awaiting_approval');setDraft(data.status==='awaiting_confirmation')}if(kind==='error')setError(data.message)})}catch(e:any){setError(e.message)}finally{setBusy(false);setReload(r=>r+1)}}
  const CurrentPageIcon=pages.find(p=>p.id===page)?.icon||Activity
  return <div className={'shell '+(collapsed?'collapsed ':'')+(theme==='dark'?'dark':'light')}>
    {mobile&&<button className="overlay" aria-label="Close menu" onClick={()=>setMobile(false)}/>}
    <aside className={'sidebar '+(mobile?'open':'')}><div className="brand"><div className="brand-icon"><Anchor size={24}/></div><div className="brand-text"><strong>Cargo AI</strong><small>Supply Chain Intelligence</small></div><button className="icon-button collapse-toggle" title="Toggle sidebar" onClick={()=>setCollapsed(!collapsed)}><PanelLeft size={19}/></button></div><button className="new-chat" title="New investigation" onClick={fresh} disabled={busy||!canInvestigate}><Plus size={19}/><span>New investigation</span></button><nav>{pages.filter(p=>p.id!=='users'||isAdmin).map(({id,label,icon:Icon})=><button title={id==='approvals'&&approvalCount?label+' · '+approvalCount+' unread':label} key={id} className={page===id?'active':''} onClick={()=>navigate(id)}><Icon size={19}/><span>{label}</span>{id==='approvals'&&approvalCount>0?<b className="cargo-approval-count" aria-label={approvalCount+' unread approval updates'}>{approvalCount>99?'99+':approvalCount}</b>:null}</button>)}</nav><div className="history"><div className="history-heading"><span>Conversations</span><button title="Show archive" className={'icon-button '+(showArchive?'active':'')} onClick={()=>setShowArchive(!showArchive)}><Archive size={15}/></button></div><label className="history-search"><Search size={15}/><input value={historySearch} onChange={e=>setHistorySearch(e.target.value)} placeholder="Search chats"/></label><small className="archive-label">{showArchive?'Archived chats':''}</small>{threads.filter(t=>!!t.archived===showArchive&&t.title.toLowerCase().includes(historySearch.toLowerCase())).map(t=><div className={'thread-row '+(thread===t.id?'selected':'')} key={t.id}><button className="thread-title" title={t.title} onClick={()=>selectThread(t.id)} disabled={busy}>{t.pinned?<Pin size={14}/>:<MessageSquare size={14}/>}<span>{t.title}</span></button><button title="Conversation actions" className="thread-more" disabled={busy} onClick={()=>setMenuThread(menuThread===t.id?undefined:t.id)}><MoreHorizontal size={16}/></button>{menuThread===t.id&&<div className="thread-menu">{[['rename','Rename',Pencil],['pin',t.pinned?'Unpin':'Pin',Pin],['archive',t.archived?'Restore':'Archive',Archive],['delete','Delete',Trash2]].map(([act,label,I]:any)=><button key={act} onClick={()=>editHistory(t,act)}><I size={14}/>{label}</button>)}</div>}</div>)}</div><div className="sidebar-foot"><span className="connection-dot" style={{background:health?.database?'#36bfa2':'#e7ab50'}}/><span>{health?.database?'Database connected':'Database unavailable'}</span><button title="Refresh connection" className="icon-button" onClick={()=>setReload(r=>r+1)}><RefreshCw size={14}/></button></div><div className="account-area">{accountOpen&&<div className="account-menu"><small>{profile?.email}</small><button onClick={()=>setTheme(theme==='dark'?'light':'dark')}>{theme==='dark'?<Sun size={16}/>:<Moon size={16}/>} {theme==='dark'?'Light appearance':'Dark appearance'}</button><button disabled={busy} onClick={()=>void signOutWorkspace()}><LogOut size={16}/> Sign out</button></div>}<button className="account-button" title="Account settings" onClick={()=>setAccountOpen(!accountOpen)}><span className="avatar">{(profile?.name||profile?.email||'C').slice(0,1).toUpperCase()}</span><span className="account-text"><b>{profile?.name||profile?.email||'Employee'}</b><small>{profile?.role||'Loading'}</small></span><MoreHorizontal size={17}/></button></div></aside>
    <main className="main"><header><div className="header-left"><button className="mobile-menu icon-button" onClick={()=>setMobile(true)} aria-label="Open menu"><Menu size={23}/></button><h1 className="cargo-page-title"><span className="cargo-page-icon" aria-hidden="true"><CurrentPageIcon size={19}/></span>{pages.find(p=>p.id===page)?.label}</h1></div><div className="header-meta">
      {profile&&<button type="button" className={'cargo-alert-bell '+(approvalCount?'has-alert':'')} title={approvalCount?approvalCount+' unread approval updates':'Approvals'} aria-label={approvalCount?'Approvals: '+approvalCount+' unread updates':'Approval notifications'} onClick={()=>navigate('approvals')}><Bell size={20}/>{approvalCount>0&&<b className="cargo-approval-count">{approvalCount>99?'99+':approvalCount}</b>}</button>}
      <span className="status neutral">
        <ShieldCheck size={14}/>
        {' '}{profile?.role.toUpperCase() || 'ROLE UNAVAILABLE'}
      </span><span className="snapshot"><Clock size={14}/> Snapshot · {health?.snapshot?.slice(0,10)||'2026-12-08'}</span><span className="gemini-tag"><span style={{background:health?.gemini_configured?'#35a997':'#e2a653'}}/>Gemini {health?.gemini_configured?'configured':'not configured'}</span></div></header>
    {profileError&&<ErrorBox message={profileError}
      onRetry={()=>setReload(r=>r+1)}/>}
    {page==='assistant'?<section className="chat"><div className="chat-scroll" ref={scroll} onScroll={onScroll}><div className="chat-content">
      {!messages.length&&!busy?<div className="welcome cargo-hero"><div className="cargo-emblem" aria-hidden="true"><div className="cargo-orbit"/><div className="cargo-medallion"><Anchor size={46} strokeWidth={2.5}/></div><div className="cargo-pedestal"/></div><div className="eyebrow">CARGO AI / INTELLIGENCE WORKSPACE</div><h2>Intelligence in motion.<span>Confidence in every decision.</span></h2><p>Investigate disruptions. Anticipate risks. Make informed decisions.</p><div className="suggestions">{suggestions.map(({icon:Icon,title,prompt},i)=><button key={title} onClick={()=>send(prompt)} disabled={!canInvestigate||busy} aria-label={title+': '+prompt}><span className="suggestion-icon"><Icon size={25} strokeWidth={2.2}/></span><div><b>{['Shipment Intelligence','Risk Intelligence','Inventory Intelligence','Cost Optimization'][i]}</b><small>{['Investigate delays and evidence','Prioritize critical shipments','Explore stock cover and alternatives','Plan mitigation within budget'][i]}</small></div><ChevronRight size={18}/></button>)}</div></div>:<div className="conversation">{messages.map((m,i)=>m.role==='user'?<div className="user-msg" key={m.id||i}>{m.content}</div>:<Report key={m.id||i} text={m.content}/>)}{(events.length>0||busy)&&<Progress events={events} busy={busy}/>}</div>}
      {draft&&<div className="notice cargo-draft-notice"><ShieldCheck size={20}/><div><b>Private recommendation ready</b><p>Not yet sent to management. Review the proposal and confirm submission.</p></div><button onClick={()=>navigate('approvals')}>Review draft <ArrowRight size={16}/></button></div>}{pending&&<div className="notice"><ShieldCheck size={20}/><div><b>Planner review requested</b><p>This is a simulated recommendation only.</p></div><button onClick={()=>navigate('approvals')}>Review <ArrowRight size={16}/></button></div>}{error&&<ErrorBox message={error}/>}<div ref={bottom}/>
    </div></div>{!atBottom&&<button className="jump-bottom" onClick={jump}><ArrowDown size={16}/> Latest</button>}<div className="composer-wrap"><form className="composer" onSubmit={e=>{e.preventDefault();send(input)}}><textarea rows={1} disabled={!canInvestigate||busy}
    placeholder={canInvestigate
      ? "Ask Cargo AI Agent anything…"
      : "Read-only access. Investigation permission required."} value={input} onChange={e=>setInput(e.target.value)} onKeyDown={e=>{if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();send(input)}}} aria-label="Message"/><button className="send" type="submit" disabled={busy||!input.trim()||!canInvestigate} aria-label="Send"><ArrowUp size={23}/></button></form><small>Classroom data · Recommendations require human verification. No real operational actions.</small></div></section>:page==='dashboard'?<Dashboard canInvestigate={canInvestigate} onInvestigate={id=>send('Investigate shipment '+id,true)}/>:page==='investigations'?<Investigations canInvestigate={canInvestigate} onResume={resume} onOpen={selectThread}/>:page==='intelligence'?<Intelligence/>:page==='scenario'?<Scenario/>:page==='users'?(isAdmin&&profile?<div className="page"><UserManagement currentUid={profile.uid}/><AccessManagement/></div>:<ErrorBox message="Administrator access required."/>):<Approvals canApprove={canApprove} canSubmit={canInvestigate} alerts={approvalAlerts} onUpdate={()=>{setDraft(false);setReload(r=>r+1)}}/>}
    {canInvestigate && <QuickAssistant key={profile?.uid} onAgentPage={page==='assistant'} mainBusy={busy} onChanged={()=>setReload(r=>r+1)} onApproval={()=>navigate('approvals')}/>}
    </main>
  </div>
}


function Dashboard({onInvestigate,canInvestigate}:{
      onInvestigate:(id:string)=>void,
      canInvestigate:boolean
    }){
  const [data,setData]=useState<any>(),[shipments,setShipments]=useState<any[]>([]),[query,setQuery]=useState(''),[hub,setHub]=useState(''),[status,setStatus]=useState(''),[carrier,setCarrier]=useState(''),[riskFilter,setRiskFilter]=useState(''),[err,setErr]=useState(''),[loaded,setLoaded]=useState(false),[limit,setLimit]=useState(50)
  useEffect(()=>{api<any>('/dashboard').then(setData).catch(e=>setErr(e.message));api<any[]>('/shipments').then(setShipments).catch(e=>setErr(e.message)).finally(()=>setLoaded(true))},[])
  const filtered=shipments.filter(s=>(!hub||s.destination_hub_id===hub)&&(!status||s.current_status===status)&&(!carrier||s.carrier_id===carrier)&&(!riskFilter||s.risk_level===riskFilter||(riskFilter==='High or Critical'&&['High','Critical'].includes(s.risk_level)))&&(!query||JSON.stringify(s).toLowerCase().includes(query.toLowerCase())))
  const filterKpi=(label:string)=>{setStatus(label==='Delayed shipments'?'Delayed':'');setRiskFilter(label==='High / critical risk'?'High or Critical':'');setHub('');setCarrier('');setQuery('');document.querySelector('.shipment-table')?.scrollIntoView({behavior:'smooth'})}
  return <div className="page dashboard-page"><div className="page-heading"><div><div className="page-kicker">CARGO AI / OPERATIONS</div><h2>Operations Control Tower</h2><p>Historical shipment and inventory snapshot, not live tracking.</p></div></div>{err&&<ErrorBox message={err}/>} {!data&&!err?<Loader/>:data&&<><div className="control-overview"><section className="control-hero"><div className="page-kicker">RISK EXPOSURE / HISTORICAL RECORDS</div><strong>{number(data.high_risk)}<small> / {number(data.total_shipments)}</small></strong><h3>High or critical risk shipments</h3><p>Review the affected shipment records before planning mitigation.</p><button className="control-cta" onClick={()=>filterKpi('High / critical risk')}>Explore priority shipments <ArrowRight size={16}/></button></section><section className="control-risk"><h3>Risk composition</h3><div className="risk-strip">{Object.entries(data.risk_distribution||{}).map(([name,value])=><span key={name} title={`${name}: ${value}`} style={{flex:Number(value),background:riskColors[name]||'#a8b4bf'}}/>)}</div><div className="risk-breakdown">{Object.entries(data.risk_distribution||{}).map(([name,value])=><button key={name} onClick={()=>{setRiskFilter(name);setStatus('');setHub('');setCarrier('');setQuery('');document.querySelector('.shipment-table')?.scrollIntoView({behavior:'smooth'})}}><i style={{background:riskColors[name]}}/><span>{name}</span><b>{String(value)}</b></button>)}</div></section></div><div className="kpis control-metrics">{[{label:'Total shipments',v:number(data.total_shipments),icon:Ship},{label:'Delayed shipments',v:number(data.statuses?.Delayed||0),icon:Clock},{label:'High / critical risk',v:number(data.high_risk),icon:AlertTriangle},{label:'Stock cover ≤ 3 days',v:number(data.stock_cover_le_3_count),icon:Package},{label:'Remaining budget',v:currency(data.budget_remaining_inr),icon:Wallet},{label:'Pending reviews',v:number(data.pending_approvals),icon:ShieldCheck}].map(({label,v,icon:Icon})=><div className={"kpi "+(["Total shipments","Delayed shipments","High / critical risk"].includes(label)?"clickable":"")} key={label} role={["Total shipments","Delayed shipments","High / critical risk"].includes(label)?"button":undefined} tabIndex={["Total shipments","Delayed shipments","High / critical risk"].includes(label)?0:undefined} onKeyDown={e=>{if(["Total shipments","Delayed shipments","High / critical risk"].includes(label)&&(e.key==="Enter"||e.key===" ")){e.preventDefault();filterKpi(label)}}} onClick={()=>{if(["Total shipments","Delayed shipments","High / critical risk"].includes(label))filterKpi(label)}}><Icon size={20}/><small>{label}</small><strong>{v}</strong></div>)}</div><div className="chart-grid"><div className="panel"><h3>Delayed shipment records by arrival month</h3><ResponsiveContainer width="100%" height={195}><LineChart data={data.monthly}><CartesianGrid strokeDasharray="3 3" vertical={false}/><XAxis dataKey="month" tick={{fontSize:10}} tickFormatter={s=>s.slice(2)}/><YAxis tick={{fontSize:11}}/><Tooltip/><Line isAnimationActive={false} dataKey="delayed" stroke="#129989" strokeWidth={2.5}/></LineChart></ResponsiveContainer></div><div className="panel"><h3>Risk by hub</h3><ResponsiveContainer width="100%" height={205}><BarChart data={data.hubs}><CartesianGrid vertical={false} strokeDasharray="3 3"/><XAxis dataKey="hub"/><YAxis/><Tooltip/>{['Critical','High','Medium','Low','Unknown'].map(k=><Bar isAnimationActive={false} key={k} dataKey={k} stackId="risk" fill={riskColors[k]}/>)}</BarChart></ResponsiveContainer></div><div className="panel"><h3>Carrier delay records</h3><ResponsiveContainer width="100%" height={205}><BarChart data={data.carriers}><XAxis dataKey="carrier" tick={{fontSize:9}} interval={2}/><YAxis/><Tooltip/><Bar isAnimationActive={false} dataKey="delayed" fill="#2a8e9f" radius={[3,3,0,0]}/></BarChart></ResponsiveContainer></div></div></>}
    <div className="panel shipment-table"><div className="section-head"><div><h3>Shipment records</h3><p>{filtered.length} matching records</p></div><div className="filters"><label><Search size={16}/><input placeholder="Search shipment…" value={query} onChange={e=>setQuery(e.target.value)}/></label><select value={hub} onChange={e=>setHub(e.target.value)} aria-label="Destination hub"><option value="">All hubs</option>{['HUB_W','HUB_S','HUB_N'].map(h=><option key={h}>{h}</option>)}</select><select value={status} onChange={e=>setStatus(e.target.value)} aria-label="Shipment status"><option value="">All statuses</option>{['Delayed','In Transit','At Destination','At Origin','Delivered'].map(h=><option key={h}>{h}</option>)}</select><select value={carrier} onChange={e=>setCarrier(e.target.value)} aria-label="Carrier"><option value="">All carriers</option>{Array.from(new Set(shipments.map(s=>s.carrier_id))).sort().map(c=><option key={c}>{c}</option>)}</select><select value={riskFilter} onChange={e=>setRiskFilter(e.target.value)} aria-label="Risk"><option value="">All risks</option>{['High or Critical','Critical','High','Medium','Low','Unknown'].map(r=><option key={r}>{r}</option>)}</select></div></div><div className="table-wrap"><table><thead><tr>{['Shipment','Destination','Carrier','Mode','Status','Risk','Planned arrival',''].map((x,i)=><th key={i}>{x}</th>)}</tr></thead><tbody>{filtered.slice(0,limit).map(s=><tr key={s.shipment_id}><td><b>{s.shipment_id}</b></td><td>{s.destination_hub_id}</td><td>{s.carrier_id}</td><td>{s.mode}</td><td><Status value={s.current_status}/></td><td><span className={"risk-pill risk-"+(s.risk_level||"Unknown").toLowerCase()}>{s.risk_level||"Unknown"}</span></td><td>{s.planned_arrival_utc?.slice(0,10)}</td><td><button className="table-action" disabled={!canInvestigate} onClick={()=>onInvestigate(s.shipment_id)}>Investigate <ArrowRight size={14}/></button></td></tr>)}</tbody></table>{loaded&&!filtered.length&&<div className="empty-small">No matching shipments.</div>}</div>{filtered.length>limit&&<button className="small-btn" onClick={()=>setLimit(x=>x+50)}>Load 50 more</button>}<button className="small-btn" onClick={()=>downloadFile("/exports/shipments.xlsx","cargo-shipments.xlsx").catch(e=>setErr(e.message))}><Download size={14}/> Export shipment workbook</button></div>
  </div>
}
function Investigations({onResume,onOpen,canInvestigate}:{
      onResume:(i:Investigation)=>void,
      onOpen:(id:string)=>void,
      canInvestigate:boolean
    }){
  const [items,setItems]=useState<Investigation[]>(),[selected,setSelected]=useState<Investigation>(),[error,setError]=useState('')
  useEffect(()=>{api<Investigation[]>('/investigations').then(setItems).catch(e=>setError(e.message))},[])
  return <div className="page"><div className="page-heading"><div><h2>Investigation history</h2><p>Review reports, execution activity and interrupted workflows.</p></div></div>{error&&<ErrorBox message={error}/>} {!items&&!error?<Loader/>:items?.length?<div className="panel"><div className="table-wrap"><table><thead><tr><th>Investigation</th><th>Status</th><th>Created</th><th>Action</th></tr></thead><tbody>{items.map(i=><tr key={i.id}><td><b>{i.objective}</b><small className="table-id">{i.id.slice(0,10)}</small></td><td><Status value={i.status}/></td><td>{date(i.created_at)}</td><td className="actions"><button className="small-btn" onClick={()=>setSelected(i)}>Open</button>{canInvestigate&&['interrupted','running'].includes(i.status)?<button className="small-btn primary" onClick={()=>onResume(i)}>Resume</button>:null}</td></tr>)}</tbody></table></div></div>:<div className="empty panel"><ClipboardList size={34}/><h3>No investigations yet</h3><p>Start a conversation to build your investigation history.</p></div>}{selected&&<div className="panel selected-report"><div className="section-head"><h3>Investigation detail</h3><button className="icon-button" onClick={()=>setSelected(undefined)} aria-label="Close report"><X size={20}/></button></div><Report text={selected.report||'Report not available yet.'}/><Progress events={JSON.parse(selected.trace||'[]')} busy={false}/><button className="small-btn" onClick={()=>onOpen(selected.thread_id)}>Open conversation</button></div>}</div>
}
function Approvals({onUpdate,canApprove,canSubmit,alerts}:{
  onUpdate:()=>void,
  canApprove:boolean,
  canSubmit:boolean,
  alerts:ApprovalAlerts<Approval>
}){
  const {items,error:fetchError,unreadIds,markRead}=alerts
  const [err,setErr]=useState('')
  const [working,setWorking]=useState(false)
  const [reason,setReason]=useState('')
  const [selected,setSelected]=useState<string>()
  const [result,setResult]=useState('')
  const [filter,setFilter]=useState<'mine'|'review'>(()=>
    canApprove&&(items||[]).some(a=>a.can_review&&unreadIds.has(a.id))?'review':'mine')
  async function refresh(){setErr('');await alerts.refresh()}
  useEffect(()=>{void alerts.refresh()},[alerts.refresh])
  const myRequests=(items||[]).filter(
    a=>a.own_request===true
  )

  const reviewRequests=(items||[]).filter(
    a=>a.own_request===false && a.can_review===true
  )

  const visible=filter==='mine'
    ?myRequests
    :reviewRequests

  const mineUnread=myRequests.filter(a=>unreadIds.has(a.id)).length
  const reviewUnread=reviewRequests.filter(a=>unreadIds.has(a.id)).length
  const visibleUnread=visible.filter(a=>unreadIds.has(a.id))

  async function submitDraft(a:Approval){
    if(working||!canSubmit||!a.own_request||a.status!=='draft')return
    if(!window.confirm('Send this exact simulated recommendation and evidence for independent manager review? No real action will be executed.'))return
    setWorking(true);setErr('');setResult('')
    try {
      await api('/approvals/'+a.id+'/submit',{method:'POST'})
      setResult('Request submitted for independent review. No real action has been executed.')
      await refresh();onUpdate()
    } catch(e:any){setErr(e.message||'Unable to submit the draft.')}
    finally{setWorking(false)}
  }

  async function decide(a:Approval,decision:string){

    if(
      working ||
      !canApprove ||
      a.own_request ||
      a.can_review!==true ||
      a.status!=='pending'
    ){
      setErr('You cannot review this request.')
      return
    }

    if(decision==='reject'&&!reason.trim()){
      setErr('Enter a reason for rejection.')
      return
    }

    setWorking(true)
    setErr('')
    setResult('')

    let completed=false
    let failure=''

    try{
      await stream(
        '/approvals/'+a.id+'/decision',
        {decision,reason},
        (kind,d)=>{
          if(kind==='result'){
            completed=true
            setResult(d.text)
          }
          if(kind==='error'){
            failure=d.message
          }
        }
      )

      if(failure)throw new Error(failure)

      if(!completed){
        throw new Error('Review completion not confirmed.')
      }

      setSelected(undefined)
      setReason('')
      await refresh()
      onUpdate()

    }catch(e:any){
      setErr(e.message)
    }finally{
      setWorking(false)
    }
  }

  return <div className="page">

    <div className="page-heading">
      <div>
        <h2>Planner approvals</h2>
        <p>
          Independent human review.
          All decisions are simulations only.
        </p>
      </div>
    </div>

    <div className="panel">
      <div className="actions">

        <button
          className={'small-btn '+(
            filter==='mine'?'primary':''
          )}
          disabled={working}
          onClick={()=>{
            setFilter('mine')
            setSelected(undefined)
            setReason('')
          }}
        >
          My Requests ({myRequests.length}) {mineUnread>0&&<b className="cargo-approval-count" aria-label={mineUnread+' unread'}>{mineUnread}</b>}
        </button>

        {canApprove&&<button
          className={'small-btn '+(
            filter==='review'?'primary':''
          )}
          disabled={working}
          onClick={()=>{
            setFilter('review')
            setSelected(undefined)
            setReason('')
          }}
        >
          Requests for Review ({reviewRequests.length}) {reviewUnread>0&&<b className="cargo-approval-count" aria-label={reviewUnread+' unread'}>{reviewUnread}</b>}
        </button>}

        <button
          className="small-btn"
          disabled={working}
          onClick={refresh}
        >
          <RefreshCw size={14}/> Refresh
        </button>
        {visibleUnread.length>0&&<button type="button" className="small-btn cargo-mark-read" onClick={()=>markRead(visibleUnread)}><Check size={15}/> Mark as read ({visibleUnread.length})</button>}

      </div>
    </div>

    {err&&<ErrorBox message={err}/>}
    {fetchError&&<ErrorBox message={fetchError} onRetry={refresh}/>}

    {!items&&!err&&!fetchError?<Loader/>:visible.length?

      visible.map(a=>
        <div className={'panel approval-card'+(unreadIds.has(a.id)?' cargo-approval-unread':'')} key={a.id}>

          <div className="section-head">
            <div>
              <h3>Simulated mitigation review</h3>
              <p>
                {date(a.created_at)}
                {' · '}
                {a.own_request
                  ?'My request'
                  :'Independent review'}
              </p>
            </div>

            <div className="cargo-approval-status"><Status value={a.status}/>{unreadIds.has(a.id)&&<button type="button" className="cargo-approval-new" title="Mark this update as read" onClick={()=>markRead([a])}><span aria-hidden="true"/>{a.status==='pending'?'New request':a.status==='draft'?'Draft ready':'New decision'}<Check size={12}/></button>}</div>
          </div>

          <div className="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Shipment</th>
                  <th>Estimated cost</th>
                  <th>Rate evidence</th>
                  <th>Feasibility</th>
                </tr>
              </thead>

              <tbody>
                {a.payload?.candidates?.map(
                  (r:any,i:number)=>
                    <tr key={i}>
                      <td>{r.shipment_id}</td>
                      <td>{typeof r.cost_inr==='number'&&Number.isFinite(r.cost_inr)?new Intl.NumberFormat('en-IN',{style:'currency',currency:'INR',minimumFractionDigits:2,maximumFractionDigits:2}).format(r.cost_inr):'Not available'}</td>
                      <td>{r.rate_id}</td>
                      <td>{r.status}</td>
                    </tr>
                )}
              </tbody>
            </table>
          </div>

          {!a.payload?.candidates?.length&&
            <p>No candidate details available.</p>
          }

          <ReviewPacket packet={a.payload}/>
          {a.status==='draft'&&a.own_request?
            <div className="cargo-draft-confirm"><div><b>Private draft · not submitted</b><p>Review the proposed action, estimated cost and evidence above. Only confirm when you are ready to send this request to a manager.</p></div><button className="small-btn primary" disabled={working||!canSubmit} onClick={()=>void submitDraft(a)}><ShieldCheck size={16}/> Confirm &amp; submit</button></div>
          :a.status==='pending'?

            a.own_request?

              <div className="notice">
                <Clock size={20}/>
                <div>
                  <b>Awaiting independent review</b>
                  <p>
                    You cannot approve your own request.
                    Another Manager or Admin must review it.
                  </p>
                </div>
              </div>

            :!canApprove||a.can_review!==true?

              <p>Review permission required.</p>

            :selected===a.id?

              <div className="review-form">

                <p>
                  Your reviewer identity is verified
                  through Firebase authentication.
                </p>

                <label>
                  Review notes / rejection reason
                  <textarea
                    value={reason}
                    maxLength={1200}
                    disabled={working}
                    onChange={e=>setReason(e.target.value)}
                  />
                </label>

                <div className="actions">

                  <button
                    className="small-btn primary"
                    disabled={working}
                    onClick={()=>decide(a,'approve')}
                  >
                    Approve simulation
                  </button>

                  <button
                    className="small-btn danger"
                    disabled={working}
                    onClick={()=>decide(a,'reject')}
                  >
                    Reject & replan
                  </button>

                  <button
                    className="small-btn"
                    disabled={working}
                    onClick={()=>setSelected(undefined)}
                  >
                    Cancel
                  </button>

                </div>
              </div>

            :<button
                className="small-btn primary"
                disabled={working}
                onClick={()=>{
                  setReason('')
                  setSelected(a.id)
                }}
              >
                Review request
              </button>

          :<p>
            Reviewed by {a.reviewer||'Unknown'}
            {a.reason?' · '+a.reason:''}
          </p>}

        </div>
      )

    :<div className="empty panel">
        <ShieldCheck size={34}/>
        <h3>
          {filter==='mine'
            ?'No drafts or requests'
            :'No requests awaiting your review'}
        </h3>
        <p>
          {filter==='mine'
            ?'Ask Cargo AI to prepare an eligible mitigation recommendation for simulated review.'
            :'Pending requests from other users will appear here.'}
        </p>
      </div>
    }

    {working&&<Loader/>}

    {result&&<div className="panel">
      <Report text={result}/>
    </div>}

  </div>
}

createRoot(document.getElementById('root')!).render(
  <Auth>
    <App />
  </Auth>
)