import {useEffect,useRef,useState} from 'react'
import {createPortal} from 'react-dom'
import {Anchor, Sparkles, X, ArrowUp, Plus, Ship, Package, Wallet, ShieldCheck, ArrowRight, LoaderCircle} from 'lucide-react'
import Markdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import {stream} from './api'

const samples=[
 {icon:Ship,label:'Shipment risks',question:'Which five shipments require immediate attention and why?'},
 {icon:Package,label:'Inventory exposure',question:'Identify shipments with critical stock-out risks.'},
 {icon:Wallet,label:'Budget availability',question:'Review available logistics budgets and mitigation opportunities.'},
]
type Message={role:'user'|'assistant',content:string}
function CargoRobot({working=false}:{working?:boolean}){
 return <span className={'cargo-robot'+(working?' is-working':'')} aria-hidden="true">
   <span className="cargo-robot-shadow"/>
   <span className="cargo-robot-leg left"/><span className="cargo-robot-leg right"/>
   <span className="cargo-robot-body"><Anchor size={17} strokeWidth={2.5}/></span>
   <span className="cargo-robot-arm left"><span/></span><span className="cargo-robot-arm right"><span/></span>
   <span className="cargo-robot-head"><span className="cargo-robot-antenna"/><span className="cargo-robot-visor"><i/><i/><em/></span></span>
 </span>
}
export default function QuickAssistant({mainBusy,onChanged,onApproval,onAgentPage}:{mainBusy:boolean,onChanged:()=>void,onApproval:()=>void,onAgentPage:boolean}){
 const [open,setOpen]=useState(false),[messages,setMessages]=useState<Message[]>([]),[thread,setThread]=useState<string>()
 const [question,setQuestion]=useState(''),[loading,setLoading]=useState(false),[error,setError]=useState(''),[status,setStatus]=useState('')
 const launcher=useRef<HTMLButtonElement>(null),input=useRef<HTMLTextAreaElement>(null),messageScroll=useRef<HTMLDivElement>(null),running=useRef(false)
 const blocked=status==='awaiting_confirmation'||status==='awaiting_approval'
 useEffect(()=>{if(open)input.current?.focus({preventScroll:true})},[open])
 useEffect(()=>{const el=messageScroll.current;if(open&&el)el.scrollTop=el.scrollHeight},[open,messages,loading,error,status])
 const close=()=>{setOpen(false);requestAnimationFrame(()=>launcher.current?.focus({preventScroll:true}))}
 const reset=()=>{if(running.current)return;setMessages([]);setThread(undefined);setQuestion('');setStatus('');setError('');input.current?.focus({preventScroll:true})}
 async function ask(text:string){
   const value=text.trim()
   if(!value||running.current||mainBusy||blocked)return
   running.current=true;setLoading(true);setError('');setQuestion('')
   setMessages(m=>[...m,{role:'user',content:value}])
   try {
     await stream('/chat',{message:value,thread_id:thread??null},(type,data)=>{
       if(type==='result'){
         setThread(data.thread_id)
         setMessages(m=>[...m,{role:'assistant',content:data.text}])
         setStatus(data.status)
       }
       if(type==='error')setError(data.message||'The assistant could not finish this request.')
     })
   }catch(e){setError(e instanceof Error?e.message:'Unable to connect. Please try again.')}
   finally{running.current=false;setLoading(false);onChanged()}
 }
 return createPortal(<div className={'cargo-quick cargo-quick-compact'+(onAgentPage?' cargo-quick--agent':'')} onKeyDown={e=>{if(e.key==='Escape')close()}}>
   {open&&<section className="cargo-quick-panel" aria-label="Quick Cargo AI assistant">
     <header className="cargo-quick-head"><div className="cargo-quick-mark"><span className="cargo-robot-mini" aria-hidden="true"><i/><i/></span></div><div><strong>Cargo AI</strong><small>Quick assistant</small></div><button type="button" title="New chat" aria-label="New quick chat" disabled={loading} onClick={reset}><Plus size={20}/></button><button type="button" aria-label="Close assistant" onClick={close}><X size={20}/></button></header>
     <div className="cargo-quick-messages" ref={messageScroll} aria-live="polite">
       {!messages.length&&<div className="cargo-quick-welcome"><h3>What can I help you explore?</h3><p>Ask a supply chain question without leaving this page.</p>{samples.map(({icon:Icon,label,question})=><button key={label} type="button" disabled={mainBusy||loading} onClick={()=>void ask(question)}><Icon size={18}/><span>{label}</span><ArrowRight size={15}/></button>)}</div>}
       {messages.map((m,i)=><div className={'cargo-quick-message '+m.role} key={i}>{m.role==='assistant'?<><small><Sparkles size={13}/> Cargo AI</small><div className="markdown"><Markdown remarkPlugins={[remarkGfm]}>{m.content}</Markdown></div></>:m.content}</div>)}
       {loading&&<div className="cargo-quick-progress"><LoaderCircle size={17} className="cargo-spin"/> Checking operational evidence…</div>}
       {blocked&&<div className="cargo-quick-draft"><ShieldCheck size={18}/><div><b>{status==='awaiting_confirmation'?'Private draft ready':'Awaiting manager review'}</b><p>{status==='awaiting_confirmation'?'Nothing has been sent yet. Open the proposal when you are ready to confirm.':'Review the status from the approvals page.'}</p><button onClick={()=>{close();onApproval()}}>Open approvals <ArrowRight size={14}/></button></div></div>}
       {error&&<p className="cargo-quick-error" role="alert">{error}</p>}
     </div>
     <form className="cargo-quick-form" onSubmit={e=>{e.preventDefault();void ask(question)}}>
       <textarea ref={input} rows={1} aria-label="Ask Cargo AI in quick chat" placeholder={blocked?'Start a new chat to ask another question':'Ask Cargo AI…'} maxLength={4000} value={question} onChange={e=>setQuestion(e.target.value)} disabled={loading||blocked||mainBusy} onKeyDown={e=>{if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();void ask(question)}}}/>
       <button type="submit" aria-label="Send question" disabled={!question.trim()||loading||mainBusy||blocked}><ArrowUp size={21}/></button>
     </form>
     <footer>Simulated data · Human verification required</footer>
   </section>}
   {!open&&<button type="button" ref={launcher} className="cargo-quick-launch" aria-label="Open Cargo AI quick assistant" aria-expanded={false} onClick={()=>setOpen(true)}><CargoRobot working={loading}/><span className="cargo-quick-label">{loading?'Thinking…':'Ask Cargo AI'}</span></button>}
 </div>,document.body)
}
