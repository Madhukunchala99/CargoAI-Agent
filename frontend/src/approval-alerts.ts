import {useCallback,useEffect,useRef,useState} from 'react'
import {api} from './api'

type ApprovalRow={id:string,status:string,own_request:boolean,can_review:boolean}
const storageKey=(uid:string)=>'cargo-approval-read:v1:'+uid
function readSeen(uid:string):Set<string>{
  try{
    const raw:unknown=JSON.parse(localStorage.getItem(storageKey(uid))||'[]')
    return new Set(Array.isArray(raw)?raw.filter((k):k is string=>typeof k==='string'):[])
  }catch{return new Set()}
}
export function approvalEventKey(row:ApprovalRow){
  if(row.own_request){
    if(['draft','approved','rejected'].includes(row.status))return row.id+':'+row.status
  }else if(row.can_review&&row.status==='pending')return row.id+':review'
  return undefined
}

export function useApprovalAlerts<T extends ApprovalRow>(uid:string|undefined,reload:number){
  const [snapshot,setSnapshot]=useState<{uid:string,items?:T[],error:string}>()
  const [seen,setSeen]=useState<{uid:string,keys:Set<string>}>()
  const refreshRef=useRef<()=>Promise<void>>(async()=>{})
  const refresh=useCallback(()=>refreshRef.current(),[])
  useEffect(()=>{
    if(!uid){setSnapshot(undefined);setSeen(undefined);return}
    setSeen({uid,keys:readSeen(uid)})
    const controller=new AbortController()
    let disposed=false
    let inFlight:Promise<void>|undefined
    const fetchRows=()=>{
      if(disposed)return Promise.resolve()
      if(inFlight)return inFlight
      inFlight=api<T[]>('/approvals',{signal:controller.signal})
        .then(items=>{if(!disposed)setSnapshot({uid,items,error:''})})
        .catch(e=>{if(!disposed)setSnapshot(prev=>({uid,items:prev?.uid===uid?prev.items:undefined,error:e?.message||'Approval alerts unavailable.'}))})
        .finally(()=>{inFlight=undefined})
      return inFlight
    }
    refreshRef.current=fetchRows
    const whenVisible=()=>{if(document.visibilityState==='visible')void fetchRows()}
    const syncSeen=(event:StorageEvent)=>{if(event.key===storageKey(uid))setSeen({uid,keys:readSeen(uid)})}
    // Poll only while visible; refresh immediately when returning to the workspace.
    const interval=window.setInterval(whenVisible,15000)
    window.addEventListener('focus',whenVisible)
    document.addEventListener('visibilitychange',whenVisible)
    window.addEventListener('storage',syncSeen)
    void fetchRows()
    return ()=>{
      disposed=true;controller.abort();window.clearInterval(interval)
      window.removeEventListener('focus',whenVisible)
      document.removeEventListener('visibilitychange',whenVisible)
      window.removeEventListener('storage',syncSeen)
      refreshRef.current=async()=>{}
    }
  },[uid])
  useEffect(()=>{void refresh()},[reload,refresh])
  const items=snapshot?.uid===uid?snapshot?.items:undefined
  const error=snapshot?.uid===uid?snapshot?.error||'':''
  const read=seen?.uid===uid?seen?.keys:undefined
  const unreadIds=new Set((items||[]).filter(row=>{
    const key=approvalEventKey(row)
    return !!key&&!read?.has(key)
  }).map(row=>row.id))
  const markRead=(rows:T[])=>{
    if(!uid)return
    const keys=new Set([...(read||[]),...readSeen(uid)])
    rows.forEach(row=>{const key=approvalEventKey(row);if(key)keys.add(key)})
    setSeen({uid,keys})
    try{localStorage.setItem(storageKey(uid),JSON.stringify([...keys]))}catch{/* session-only read state */}
  }
  return {items,error,refresh,unreadIds,unreadCount:unreadIds.size,markRead}
}
export type ApprovalAlerts<T extends ApprovalRow>=ReturnType<typeof useApprovalAlerts<T>>
