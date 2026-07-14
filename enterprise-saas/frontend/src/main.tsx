import React from 'react'
import ReactDOM from 'react-dom/client'
import {QueryClient,QueryClientProvider} from '@tanstack/react-query'
import {AppShell} from './layouts/AppShell'
import Dashboard from './features/dashboard/Dashboard'
import './index.css'
const queryClient=new QueryClient({defaultOptions:{queries:{staleTime:30_000,retry:1}}})
ReactDOM.createRoot(document.getElementById('root')!).render(<React.StrictMode><QueryClientProvider client={queryClient}><AppShell><Dashboard/></AppShell></QueryClientProvider></React.StrictMode>)
