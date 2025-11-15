import { useState } from 'react'

export default function UploadForm() {
  const [file, setFile] = useState(null)
  const [resp, setResp] = useState(null)

  const onFileChange = (e) => setFile(e.target.files[0])

  const upload = async () => {
    if (!file) return alert('Choose a file')
    const fd = new FormData()
    fd.append('file', file)
    const res = await fetch('http://localhost:8000/upload', { method: 'POST', body: fd })
    const j = await res.json()
    setResp(j)
  }

  return (
    <div>
      <input type="file" onChange={onFileChange} />
      <button onClick={upload} style={{marginLeft: 8}}>Upload</button>

      {resp && (
        <div style={{marginTop: 16}}>
          <h3>Response</h3>
          <pre style={{whiteSpace: 'pre-wrap'}}>{JSON.stringify(resp, null, 2)}</pre>
        </div>
      )}
    </div>
  )
}
