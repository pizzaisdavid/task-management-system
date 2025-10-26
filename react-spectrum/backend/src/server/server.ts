
import * as CrossOriginResourceSharing from 'cors'
import * as Express from 'express'
import * as FileSystem from 'fs'

const app = Express()
const port = 9122

app.use(CrossOriginResourceSharing())
app.use(Express.json({ limit: '50mb' }))

interface EntyParameters {
  date: string
  meal: string
}

interface EntryBody {
  portionSize: string
  oilFree: string
  satUp: string
  ateSlowly: string
  sipped: string
  content: string
}

if (FileSystem.existsSync('/data/entries.json') === false) {
  FileSystem.writeFileSync('/data/entries.json', JSON.stringify({}), 'utf-8');
}
const rawData = FileSystem.readFileSync('/data/entries.json', { encoding: 'utf-8' })
const data: { [dateUnderscoreMeal: string]: EntryBody } = JSON.parse(rawData)
console.log(data)

app.post(
  '/entry/:date/:meal',
  (
    request: Express.Request<EntyParameters, EntryBody>,
    response: Express.Response
  ) => {
    console.log('request.params')
    console.log(request.params)
    console.log('request.body')
    console.log(request.body)
    const rawData = FileSystem.readFileSync('/data/entries.json', { encoding: 'utf-8' })
    const data: { [date: string]: EntryBody } = JSON.parse(rawData)
    data[request.params.date + "_" + request.params.meal] = request.body
    FileSystem.writeFileSync('/data/entries.json', JSON.stringify(data, null, 2), { encoding: 'utf-8' })
    response.json({ status: 'success' })
  })

app.get(
  '/entries',
  (
    request: Express.Request,
    response: Express.Response
  ) => {
    const rawData = FileSystem.readFileSync('/data/entries.json', { encoding: 'utf-8' })
    const data: { [date: string]: EntryBody } = JSON.parse(rawData)
    response.json(data)
  })

app.listen(port, () => {
  console.log(`app listening on port ${port}`)
})

process.on('uncaughtException', (error) => {
  console.log(error)
  process.exit(667)
})



