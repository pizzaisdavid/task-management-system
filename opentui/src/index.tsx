import { render, useKeyboard } from "@opentui/react"
import { useState } from "react"

import { Lane } from "./lane"

function App() {
  const [focus, setFocus] = useState<{ container: string, index: number }>({ container: 'lane', index: 0 })

  useKeyboard((key) => {
    if (key.name === "left") {
      if (focus.container === "lane") {
        if (focus.index === 0) {
          // none
        } else if (focus.index === 1) {
          setFocus({ container: focus.container, index: 0 })
        } else if (focus.index === 2) {
          setFocus({ container: focus.container, index: 1 })
        } else if (focus.index === 3) {
          setFocus({ container: focus.container, index: 2 })
        } else if (focus.index === 4) {
          setFocus({ container: focus.container, index: 3 })
        }
      }
    }

    if (key.name === "right") {
      if (focus.container === "lane") {
        if (focus.index === 0) {
          setFocus({ container: focus.container, index: 1 })
        } else if (focus.index === 1) {
          setFocus({ container: focus.container, index: 2 })
        } else if (focus.index === 2) {
          setFocus({ container: focus.container, index: 3 })
        } else if (focus.index === 3) {
          setFocus({ container: focus.container, index: 4 })
        } else if (focus.index === 4) {
          // none
        }
      }
    }
  })

  const options = [
    { name: "Option 1", description: "Option 1 description", value: "opt1" },
    { name: "Option 2", description: "Option 2 description", value: "opt2" },
    { name: "Option 3", description: "Option 3 description", value: "opt3" },
  ]

  return (
    <box style={{ flexDirection: 'column' }}>
      <box style={{ flexDirection: 'row' }}>
        <Lane title="tasks" description="backlog" cards={options} isFocused={focus.index === 0} style={{ width: '20%' }}></Lane>
        <Lane title="tasks" description="selected" cards={options} isFocused={focus.index === 1} style={{ width: '20%' }}></Lane>
        <Lane title="steps" description="actionable" cards={options} isFocused={focus.index === 2} style={{ width: '20%' }}></Lane>
        <Lane title="steps" description="needs Lucia" cards={options} isFocused={focus.index === 3} style={{ width: '20%' }}></Lane>
        <Lane title="steps" description="waiting for external" cards={options} isFocused={focus.index === 4} style={{ width: '20%' }}></Lane>
      </box>
      <box style={{ height: 1, width: '100%', backgroundColor: '#242f38' }}>
        <text>
          <span>{' '}</span>
          <span fg="#f4a02b">t</span>
          <span>{' '}</span>
          <span>Create task</span>
        </text>
      </box>
    </box>
  )
}

render(<App />)