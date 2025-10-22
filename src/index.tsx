import { render, useKeyboard } from "@opentui/react"
import { useCallback, useState } from "react"

import type { SelectOption } from "@opentui/core"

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
      <box style={{ border: false, height: 'auto', width: '25%' }}>
        <box style={{ flexDirection: 'column' }}>
          <text>test</text>
          <select
            focused={focused === 0}
            style={{ height: '100%' }}
            showDescription={false}
            options={options}
            onChange={(index, option) => {
              setSelectedIndex(index)
              console.log("Selected:", option)
            }}
          />
        </box>
      </box>
      <box style={{ border: false, height: "auto", width: '25%' }}>
        <box style={{ flexDirection: 'column' }}>
          <text>test</text>
          <select
            focused={focused === 1}
            style={{ height: '100%' }}
            options={options}
            showDescription={false}
            onChange={(index, option) => {
              setSelectedIndex(index)
              console.log("Selected:", option)
            }}
          />
        </box>
      </box>
      <box style={{ border: false, height: "auto", width: '25%' }}>
        <box style={{ flexDirection: 'column' }}>
          <text>test</text>
          <select
            focused={focused === 2}
            style={{ height: '100%' }}
            options={options}
            showDescription={false}
            onChange={(index, option) => {
              setSelectedIndex(index)
              console.log("Selected:", option)
            }}
          />
        </box>
      </box>
      <box style={{ border: false, height: "auto", width: '25%' }}>
        <box style={{ flexDirection: 'column' }}>
          <text>test</text>
          <select
            focused={focused === 3}
            style={{ height: '100%' }}
            options={options}
            showDescription={false}
            onChange={(index, option) => {
              setSelectedIndex(index)
              console.log("Selected:", option)
            }}
          />
        </box>
      </box>
    </box>
  )
}

render(<App />)