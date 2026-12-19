
const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

export async function periksaUrl(url) {
  const response = await fetch(`${API_URL}/scan/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ url }),
  });

  const data = await response.json();

  if (!response.ok) {
    throw new Error(
      data.detail || "Terjadi kesalahan saat memeriksa URL."
    );
  }

  return data;
}


