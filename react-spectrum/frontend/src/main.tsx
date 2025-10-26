
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import { defaultTheme, Provider } from '@adobe/react-spectrum'

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <Provider theme={defaultTheme} colorScheme="light">
      <App />
    </Provider>
  </React.StrictMode>
)
