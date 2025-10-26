
import {
  Button,
  Form,
  Radio,
  RadioGroup,
  TextArea,
} from "@adobe/react-spectrum"

import { useEffect, useState } from "react"
import { getEntries, saveEntry, type EntryBody } from "./backend"

function App() {
  const yesterday = getYesterday()
  const today = getToday()

  const priorityOrderings = [
    yesterday + '_breakfast',
    yesterday + '_lunch',
    yesterday + '_snack',
    yesterday + '_dinner',
    today + '_breakfast',
    today + '_lunch',
    today + '_snack',
    today + '_dinner',
  ]

  const [, setMeals] = useState<{ [dateUnderscoreMeal: string]: EntryBody }>({})

  const [yesterdayBreakfast, setYesterdayBreakfast] = useState<EntryBody | {}>()
  const [yesterdayLunch, setYesterdayLunch] = useState<EntryBody | {}>()
  const [yesterdaySnack, setYesterdaySnack] = useState<EntryBody | {}>()
  const [yesterdayDinner, setYesterdayDinner] = useState<EntryBody | {}>()

  const [todayBreakfast, setTodayBreakfast] = useState<EntryBody | {}>()
  const [todayLunch, setTodayLunch] = useState<EntryBody | {}>()
  const [todaySnack, setTodaySnack] = useState<EntryBody | {}>()
  const [todayDinner, setTodayDinner] = useState<EntryBody | {}>()

  const [selectedDay, setSelectedDay] = useState<string>()
  const [selectedMeal, setSelectedMeal] = useState<string>()
  const [, setSelectedEntry] = useState<EntryBody>()

  const [portionSize, setPortionSize] = useState<string>()
  const [oilFree, setOilFree] = useState<string>()
  const [satUp, setSatUp] = useState<string>()
  const [ateSlowly, setAteSlowly] = useState<string>()
  const [sipped, setSipped] = useState<string>()
  const [content, setContent] = useState<string>()

  useEffect(() => {
    const f = async () => {
      const baseUrl = `${window.location.protocol}//${window.location.hostname}:9122`
      const m = await getEntries(baseUrl)

      setYesterdayBreakfast(m[yesterday + '_breakfast'] || {})
      setYesterdayLunch(m[yesterday + '_lunch'] || {})
      setYesterdaySnack(m[yesterday + '_snack'] || {})
      setYesterdayDinner(m[yesterday + '_dinner'] || {})

      setTodayBreakfast(m[today + '_breakfast'] || {})
      setTodayLunch(m[today + '_lunch'] || {})
      setTodaySnack(m[today + '_snack'] || {})
      setTodayDinner(m[today + '_dinner'] || {})
      setMeals(m)

      for (let i = 0; i < priorityOrderings.length; i++) {
        const priorityOrdering = priorityOrderings[i]
        if (m[priorityOrdering] === undefined) {
          const parts = priorityOrdering.split('_')
          setSelectedDay(parts[0])
          setSelectedMeal(parts[1])
          break
        }
        if (priorityOrderings.length - 1 === i) {
          setSelectedDay('today')
          setSelectedMeal('dinner')
        }
      }

      setSelectedEntry(m[selectedDay + '_' + selectedMeal] || {})
    }

    f()
  }, [])

  function submit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault()
    const baseUrl = `${window.location.protocol}//${window.location.hostname}:9122`
    saveEntry(baseUrl, selectedDay!, selectedMeal!, {
      portionSize: portionSize!,
      oilFree: oilFree!,
      satUp: satUp!,
      ateSlowly: ateSlowly!,
      sipped: sipped!,
      content: content!
    })
  }

  return (
    <Form
      labelPosition="side"
      labelAlign="start"
      onSubmit={submit}
    >
      <RadioGroup
        label="Day"
        orientation="horizontal"
        isRequired={true}
        value={selectedDay}
        onChange={setSelectedDay}
        isDisabled={true}
      >
        <Radio value={yesterday}>{'Yesterday ' + formatShortLabel(yesterdayBreakfast, yesterdayLunch, yesterdaySnack, yesterdayDinner)}</Radio>
        <Radio value={today}>{'Today ' + formatShortLabel(todayBreakfast, todayLunch, todaySnack, todayDinner)}</Radio>
      </RadioGroup>
      <RadioGroup
        label="Meal"
        orientation="horizontal"
        isRequired={true}
        value={selectedMeal}
        onChange={setSelectedMeal}
        isDisabled={true}
      >
        <Radio value="breakfast">{'Breakfast ' + (selectedDay === yesterday ? formatShortLabelItem(yesterdayBreakfast) : formatShortLabelItem(todayBreakfast))}</Radio>
        <Radio value="lunch">{'Lunch ' + (selectedDay === yesterday ? formatShortLabelItem(yesterdayLunch) : formatShortLabelItem(todayLunch))}</Radio>
        <Radio value="snack">{'Snack ' + (selectedDay === yesterday ? formatShortLabelItem(yesterdaySnack) : formatShortLabelItem(todaySnack))}</Radio>
        <Radio value="dinner">{'Dinner ' + (selectedDay === yesterday ? formatShortLabelItem(yesterdayDinner) : formatShortLabelItem(todayDinner))}</Radio>
      </RadioGroup>

      <RadioGroup
        label="Portion size?"
        orientation="horizontal"
        isRequired={true}
        value={portionSize}
        onChange={setPortionSize}
      >
        <Radio value="yes">Yes</Radio>
        <Radio value="no">No</Radio>
        <Radio value="na">N/A</Radio>
        <Radio value="unknown">Unknown</Radio>
      </RadioGroup>

      <RadioGroup
        label="Oil free?"
        orientation="horizontal"
        isRequired={true}
        value={oilFree}
        onChange={setOilFree}
      >
        <Radio value="yes">Yes</Radio>
        <Radio value="no">No</Radio>
        <Radio value="na">N/A</Radio>
        <Radio value="unknown">Unknown</Radio>
      </RadioGroup>

      <RadioGroup
        label="Sat up?"
        orientation="horizontal"
        isRequired={true}
        value={satUp}
        onChange={setSatUp}
      >
        <Radio value="yes">Yes</Radio>
        <Radio value="no">No</Radio>
        <Radio value="na">N/A</Radio>
        <Radio value="unknown">Unknown</Radio>
      </RadioGroup>

      <RadioGroup
        label="Ate slowly?"
        orientation="horizontal"
        isRequired={true}
        value={ateSlowly}
        onChange={setAteSlowly}
      >
        <Radio value="yes">Yes</Radio>
        <Radio value="no">No</Radio>
        <Radio value="na">N/A</Radio>
        <Radio value="unknown">Unknown</Radio>
      </RadioGroup>

      <RadioGroup
        label="Sipped?"
        orientation="horizontal"
        isRequired={true}
        value={sipped}
        onChange={setSipped}
      >
        <Radio value="yes">Yes</Radio>
        <Radio value="no">No</Radio>
        <Radio value="na">N/A</Radio>
        <Radio value="unknown">Unknown</Radio>
      </RadioGroup>

      <TextArea
        label="Content"
        isRequired={true}
        value={content}
        onChange={setContent}
      />

      <Button
        variant="primary"
        type="submit"
      >Submit</Button>
    </Form>
  )
}

function getToday(): string {
  const date = new Date()
  return formatDate(
    date.getFullYear(),
    date.getMonth() + 1,
    date.getDate()
  )
}

function getYesterday(): string {
  const date = new Date()
  date.setDate(date.getDate() - 1)
  return formatDate(
    date.getFullYear(),
    date.getMonth() + 1,
    date.getDate()
  )
}

function formatDate(year: number, month: number, day: number): string {
  const formattedYear = year + ''

  let formattedMonth = month + ''
  if (month < 10) {
    formattedMonth = '0' + formattedMonth
  }

  let formattedDay = day + ''
  if (day < 10) {
    formattedDay = '0' + formattedDay
  }

  return formattedYear + '-' + formattedMonth + '-' + formattedDay
}

function formatShortLabel(
  breakfast: EntryBody | {} | undefined,
  lunch: EntryBody | {} | undefined,
  snack: EntryBody | {} | undefined,
  dinner: EntryBody | {} | undefined,
): string {
  return formatShortLabelItem(breakfast) +
    formatShortLabelItem(lunch) +
    formatShortLabelItem(snack) +
    formatShortLabelItem(dinner)
}

function formatShortLabelItem(item: EntryBody | {} | undefined) {
  if (item === undefined) {
    return '🟨'
  }
  if (Object.keys(item).length === 0) {
    return '🟥'
  }
  return '🟩'
}

export default App