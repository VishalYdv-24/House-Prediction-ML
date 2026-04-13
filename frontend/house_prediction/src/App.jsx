import { useState } from "react";

function App() {
  const [area, setArea] = useState("");
  const [bhk, setBhk] = useState("");
  const [region, setRegion] = useState("");
  const [result, setResult] = useState(null);

  const handleSubmit = async () => {
    try {
      const res = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          area: Number(area),
          bhk: Number(bhk),
          region: region
        })
      });

      const data = await res.json();
      setResult(data.predicted_price_lakhs);
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div className="min-h-screen bg-gray-100 flex items-center justify-center">
      <div className="bg-white p-8 rounded-2xl shadow-lg w-96">
        
        <h2 className="text-2xl font-bold mb-6 text-center">
          House Price Predictor
        </h2>

        <input
          type="number"
          placeholder="Area (sq ft)"
          className="w-full p-2 border rounded mb-4"
          onChange={(e) => setArea(e.target.value)}
        />

        <input
          type="number"
          placeholder="BHK"
          className="w-full p-2 border rounded mb-4"
          onChange={(e) => setBhk(e.target.value)}
        />

        <input
          type="text"
          placeholder="Region (e.g. Andheri West)"
          className="w-full p-2 border rounded mb-4"
          onChange={(e) => setRegion(e.target.value)}
        />

        <button
          onClick={handleSubmit}
          className="w-full bg-blue-500 text-white py-2 rounded hover:bg-blue-600"
        >
          Predict
        </button>

        {result && (
          <div className="mt-6 text-center">
            <p className="text-lg font-semibold">
              ₹ {result.toFixed(2)} Lakhs
            </p>
          </div>
        )}

      </div>
    </div>
  );
}

export default App;