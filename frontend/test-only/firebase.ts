export const user={uid:'browser-admin',email:'planner@example.test',displayName:'Demo Planner',emailVerified:true,reload:async()=>{},getIdToken:async()=> 'browser-test-only'}
export const auth={currentUser:user}
export const googleProvider={}
export default {}
export const onAuthStateChanged=(_auth:any,callback:any)=>{callback(user);return ()=>{}}
export const signInWithEmailAndPassword=async()=>{}
export const signInWithPopup=async()=>{}
export const sendPasswordResetEmail=async()=>{}
export const sendEmailVerification=async()=>{}
export const signOut=async()=>{}
