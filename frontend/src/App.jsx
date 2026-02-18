import { useState, useEffect } from 'react'

function App() {
  const [transactions, setTransactions] = useState([])
  const [totalCount, setTotalCount] = useState(0)
  const [anomalyCount, setAnomalyCount] = useState(0)

  useEffect(() => {
    const ws = new WebSocket("ws://localhost:8000/stream")
    
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data)
      setTransactions(prev => [...prev, data].slice(-20))
      setTotalCount(prev => prev + 1)
      setAnomalyCount(prev => data.is_anomaly ? prev + 1 : prev)
    }

    return () => ws.close()
  }, [])

  const styles = {
    container: {
      padding: "20px",
      fontFamily: "monospace",
      maxWidth: "800px",
      margin: "0 auto"
    },
    statsBar: {
      backgroundColor: "#1a1a2e",
      padding: "15px",
      borderRadius: "8px",
      marginBottom: "20px",
      display: "flex",
      justifyContent: "space-around"
    },
    transaction: (isAnomaly) => ({
      padding: "8px 12px",
      marginBottom: "4px",
      borderRadius: "4px",
      backgroundColor: isAnomaly ? "#3d0000" : "#001a00",
      color: isAnomaly ? "#ff4444" : "#44ff44"
    })
  }

  return (
    <div style = {styles.container}>
      <h1>Anomaly Detection Dashboard</h1>

      <div style = {styles.statsBar}>
        <p>Total: {totalCount} | Anomalies: {anomalyCount} | Rate: {totalCount > 0 ? ((anomalyCount / totalCount) * 100).toFixed(1) : 0}%</p>
      </div>

      {transactions.map((tx, index) => (
      <p key = {index} style = {styles.transaction(tx.is_anomaly)}>
          Amount: {tx.amount} | Postcode: {tx.postcode} | Anomaly: {tx.is_anomaly ? "Yes" : "No"}
      </p>
))}
    </div>
  )
}

export default App

// npm run dev