import { create } from 'zustand'
import { persist } from 'zustand/middleware'
type AuthState={accessToken:string|null;tenant:string|null;setSession:(token:string,tenant:string)=>void;logout:()=>void}
export const useAuthStore=create<AuthState>()(persist(set=>({accessToken:null,tenant:null,setSession:(accessToken,tenant)=>set({accessToken,tenant}),logout:()=>set({accessToken:null,tenant:null})}),{name:'saas-session'}))
