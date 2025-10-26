
export interface EntryBody {
  portionSize: string
  oilFree: string
  satUp: string
  ateSlowly: string
  sipped: string
  content: string
}

export async function getEntries(baseUrl: string): Promise<{ [key: string]: EntryBody }> {
  try {
    const response = await fetch(`${baseUrl}/entries`, {
      headers: {
        accept: 'application/json',
        'content-type': 'application/json'
      },
      method: 'GET',
    });
    return await response.json();
  } catch (error) {
    throw new Error('Failed fetching entries')
  }
}

export async function saveEntry(
  baseUrl: string,
  date: string,
  meal: string,
  entry: EntryBody
) {
  try {
    const response = await fetch(`${baseUrl}/entry/${date}/${meal}`, {
      headers: {
        accept: 'application/json',
        'content-type': 'application/json'
      },
      method: 'POST',
      body: JSON.stringify(entry)
    });
    return await response.json();
  } catch (error) {
    throw new Error('Failed fetching entries')
  }
}
