
import { useState } from "react";

function UrlInput() {
  const [url, setUrl] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = (e) => {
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
    alert(`URL diterima: ${parsedUrl.href}`);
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
          onChange={(e) => {
            setUrl(e.target.value);
            setError("");
          }}
        />

        <button type="submit" className="search-button">
          Periksa
        </button>
      </form>

      {error && <p className="error-message">{error}</p>}
    </div>
  );
}

export default UrlInput;
