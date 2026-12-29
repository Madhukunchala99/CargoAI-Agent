import React from 'react'
import { createRoot } from 'react-dom/client'
import CargoLanding from './CargoLanding'

// Serve the public product page at the root. All other paths use the
// original authenticated app (including its existing role and API checks).
if (window.location.pathname === '/') {
  createRoot(document.getElementById('root')!).render(<CargoLanding />)
} else {
  void import('./main')
}
