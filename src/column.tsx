
export interface Input {
    title: string
    isFocused: boolean
    style: {
        width: number | "auto" | `${number}%` | undefined
    }
}

export function Column(input: Input) {

    return <box style={{ flexDirection: 'column', width: input.style.width }}>
        <text>{input.title}</text>
        <select
            focused={input.isFocused}
            style={{ height: '100%', width: '100%' }}
            showDescription={false}
            options={[
                { name: "Option 1", description: "Option 1 description", value: "opt1" },
                { name: "Option 2", description: "Option 2 description", value: "opt2" },
                { name: "Option 3", description: "Option 3 description", value: "opt3" },
            ]}
        />
    </box>
}