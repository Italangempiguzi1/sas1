import axios from 'axios'
import { useAuthStore } from '../stores/auth'

export const api = axios.create({baseURL:import.meta.env.VITE_API_URL ?? 'http://localhost:8000/api/v1',timeout:15000})
api.interceptors.request.use(config=>{const {accessToken,tenant}=useAuthStore.getState();if(accessToken)config.headers.Authorization=`Bearer ${accessToken}`;if(tenant)config.headers['X-Tenant']=tenant;return config})
api.interceptors.response.use(r=>r,async error=>{if(error.response?.status===401)useAuthStore.getState().logout();return Promise.reject(error)})
