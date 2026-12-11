
import { useLocation, useNavigate } from "react-router-dom";
import Navbar from "../components/Navbar";

function Result() {
  const location = useLocation();
  const navigate = useNavigate();

  // Mengambil hasil prediksi dari halaman Home
  const hasil = location.state?.hasil;

  // Jika halaman dibuka tanpa hasil prediksi
  if (!hasil) {
    navigate("/");
    return null;
  }

  const isJudol = hasil.label === 1;

  const probabilitasJudol =
    hasil.probabilitas.judol * 100;

  const probabilitasNonJudol =
    hasil.probabilitas.non_judol * 100;

  const onScanUlang = () => {
    navigate("/");
  };

  return (
    <div className="result-page">
      <Navbar />

      <main className="result-container">

        {/* HEADER */}
        <section className="result-heading">
          <span className="result-label">
            HASIL ANALISIS WEBSITE
          </span>

          <h1>Hasil Pemeriksaan</h1>

          <p>
            Berikut hasil identifikasi berdasarkan
            analisis Machine Learning.
          </p>
        </section>

        {/* HASIL KLASIFIKASI */}
        <section
          className={`result-card ${
            isJudol ? "result-danger" : "result-safe"
          }`}
        >

          {/* STATUS */}
          <div className="result-header">
            <div>
              <span className="result-label">
                STATUS WEBSITE
              </span>

              <h2>
                {isJudol
                  ? "Terindikasi Judi Online"
                  : "Non-Judi Online"}
              </h2>
            </div>

            <div className="result-icon">
              {isJudol ? "!" : "✓"}
            </div>
          </div>

          {/* URL */}
          <div className="result-url">
            <span>Alamat website</span>

            <p>{hasil.url}</p>
          </div>

          {/* PROBABILITAS */}
          <div className="probability-section">
            <h3>Detail Probabilitas</h3>

            {/* JUDI ONLINE */}
            <div className="probability-item">
              <div className="probability-info">
                <span>Judi Online</span>

                <strong>
                  {probabilitasJudol.toFixed(2)}%
                </strong>
              </div>

              <div className="probability-bar">
                <div
                  className="probability-fill probability-judol"
                  style={{
                    width: `${probabilitasJudol}%`,
                  }}
                />
              </div>
            </div>

            {/* NON JUDI ONLINE */}
            <div className="probability-item">
              <div className="probability-info">
                <span>Non-Judi Online</span>

                <strong>
                  {probabilitasNonJudol.toFixed(2)}%
                </strong>
              </div>

              <div className="probability-bar">
                <div
                  className="probability-fill probability-non-judol"
                  style={{
                    width: `${probabilitasNonJudol}%`,
                  }}
                />
              </div>
            </div>
          </div>

          {/* DISCLAIMER */}
          <p className="result-disclaimer">
            Hasil ini merupakan prediksi model Machine
            Learning, bukan kepastian bahwa website
            melakukan aktivitas judi online.
          </p>

        </section>

        {/* TOMBOL SCAN ULANG */}
        <div className="result-actions">
          <button
            className="search-button"
            onClick={onScanUlang}
          >
            ← Periksa Website Lain
          </button>
        </div>

      </main>

      {/* FOOTER */}
      <footer className="footer">
        <p>
          © 2026 JudiGuard. Judi Site Classification.
        </p>
      </footer>

    </div>
  );
}

export default Result;
