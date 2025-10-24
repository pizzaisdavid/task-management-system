
export interface Input {
    title: string
    description: string
    isFocused: boolean
    style: {
        width: number | "auto" | `${number}%` | undefined
    }
    cards: Card[]
}

export interface Card {
    name: string
    description: string
    value: string
}

export function Lane(input: Input) {

    return <box style={{ flexDirection: 'column', width: input.style.width }}>
        <text>{input.title}<br></br>{input.description}</text>

        <select
            focused={input.isFocused}
            style={{ height: '100%', width: '100%' }}
            backgroundColor="#1e1e1e"
            focusedBackgroundColor="#272727"
            selectedBackgroundColor={input.isFocused ? "#0178d4" : "#1e1e1e"}
            selectedTextColor="white"
            showDescription={false}
            options={input.cards}
        />
    </box>
}