
import Navbar from "../components/Navbar";
import UrlInput from "../components/UrlInput";

function Home() {
  return (
    <div className="home-container">
      <Navbar />

      <main className="home-content">
        <section className="hero-section">

          <h1>
            Identifikasi Situs Judi
            <br />
            <span> Sebelum Mengaksesnya!</span>
          </h1>

          <p className="hero-description">
            Kenali potensi website judi online melalui pemeriksaan
            alamat website berbasis Machine Learning.
          </p>

          <UrlInput />

          <p className="search-hint">
            <span>↳</span> Pemeriksaan awal hanya membutuhkan alamat website.
          </p>
        </section>

        <section className="feature-section" id="about">
          <div className="feature-item">
            <div className="feature-icon">⌕</div>
            <div>
              <h3>Analisis URL</h3>
              <p>Menganalisis karakteristik alamat website.</p>
            </div>
          </div>

          <div className="feature-item">
            <div className="feature-icon">◈</div>
            <div>
              <h3>Machine Learning</h3>
              <p>Menggunakan model klasifikasi untuk mengenali pola.</p>
            </div>
          </div>

          <div className="feature-item">
            <div className="feature-icon">⬡</div>
            <div>
              <h3>Deteksi Risiko</h3>
              <p>Membantu mengidentifikasi indikasi website berisiko.</p>
            </div>
          </div>
        </section>

        <section className="disclaimer" id="help">
          <span>ⓘ</span>
          Hasil pemeriksaan merupakan prediksi model dan bukan
          kepastian bahwa suatu website melakukan aktivitas judi online.
        </section>
      </main>

      <footer className="footer">
        <p>© 2026 JudiGuard. Judi Site Classification.</p>
      </footer>
    </div>
  );
}

export default Home;
