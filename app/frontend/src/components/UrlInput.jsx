
import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { periksaUrl } from "../services/scanService";

function UrlInput() {
  const [url, setUrl] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();

    const inputUrl = url.trim();

    if (!inputUrl) {
      setError("Masukkan alamat website terlebih dahulu.");
      return;
    }

    let parsedUrl;

    try {
      parsedUrl = new URL(
        /^https?:\/\//i.test(inputUrl)
          ? inputUrl
          : `https://${inputUrl}`
      );
    } catch {
      setError("Alamat website tidak valid.");
      return;
    }

    if (
      !["http:", "https:"].includes(parsedUrl.protocol) ||
      !parsedUrl.hostname.includes(".")
    ) {
      setError("Masukkan alamat website yang valid.");
      return;
    }

    setError("");
    setLoading(true);

    try {
      const data = await periksaUrl(parsedUrl.href);

      navigate("/result", {
        state: { hasil: data },
      });

    } catch (err) {
      setError(
        err.message || "Tidak dapat terhubung ke server."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="search-wrapper">
      <form className="url-form" onSubmit={handleSubmit}>
        <svg
          className="search-icon"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          strokeWidth="2"
        >
          <circle cx="11" cy="11" r="7" />
          <path d="M16 16L21 21" />
        </svg>

        <input
          type="text"
          className="url-input"
          placeholder="Masukkan alamat website yang ingin diperiksa..."
          value={url}
          disabled={loading}
          onChange={(e) => {
            setUrl(e.target.value);
            setError("");
          }}
        />

        <button
          type="submit"
          className="search-button"
          disabled={loading}
        >
          {loading ? "Memeriksa..." : "Periksa"}
        </button>
      </form>

      {error && (
        <p className="error-message">{error}</p>
      )}

      {loading && (
        <div className="loading-message">
          Sedang menganalisis alamat website...
        </div>
      )}
    </div>
  );
}

export default UrlInput;
