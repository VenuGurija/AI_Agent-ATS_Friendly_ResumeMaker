import Head from 'next/head'
import UploadForm from '../components/UploadForm'

export default function Home() {
  return (
    <div className="container">
      <Head>
        <title>AI Resume Agent</title>
      </Head>
      <main style={{padding: 20}}>
        <h1>AI Resume Builder & ATS Optimizer (Demo)</h1>
        <UploadForm />
      </main>
    </div>
  )
}
