import React from 'react'
import ReactDOM from 'react-dom/client'
import { BrowserRouter, Routes, Route } from 'react-router-dom'
import App from './App'
import AlertsPage from './pages/AlertsPage'
import SubmitAlert from './pages/SubmitAlert'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<App />} />
        <Route path="/alerts" element={<AlertsPage />} />
        <Route path="/submit" element={<SubmitAlert />} />
      </Routes>
    </BrowserRouter>
  </React.StrictMode>
)
