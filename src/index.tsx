import { render, useKeyboard } from "@opentui/react"
import { useCallback, useState } from "react"

import type { SelectOption } from "@opentui/core"
import { Column } from "./column"

function App() {
  const [selectedIndex, setSelectedIndex] = useState(0)

  const [focused, setFocused] = useState<0 | 1 | 2 | 3>(0)

  useKeyboard((key) => {
    if (key.name === "left") {
      if (focused === 0) {
        // none
      } else if (focused === 1) {
        setFocused(0)
      } else if (focused === 2) {
        setFocused(1)
      } else if (focused === 3) {
        setFocused(2)
      }
    } else if (key.name === "right") {
      if (focused === 0) {
        setFocused(1)
      } else if (focused === 1) {
        setFocused(2)
      } else if (focused === 2) {
        setFocused(3)
      } else if (focused === 3) {
        // none
      }
    }
  })

  const options: SelectOption[] = [
    { name: "Option 1", description: "Option 1 description", value: "opt1" },
    { name: "Option 2", description: "Option 2 description", value: "opt2" },
    { name: "Option 3", description: "Option 3 description", value: "opt3" },
  ]

  return (
    <box style={{ flexDirection: 'row' }}>
      <Column title="test" isFocused={focused === 0} style={{ width: '25%' }}></Column>
      <Column title="test" isFocused={focused === 1} style={{ width: '25%' }}></Column>
      <Column title="test" isFocused={focused === 2} style={{ width: '25%' }}></Column>
      <Column title="test" isFocused={focused === 3} style={{ width: '25%' }}></Column>
    </box>
  )
}

render(<App />)