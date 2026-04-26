import axios from "axios";

export async function analyzeCode(diff) {
  try {
    const response = await axios.post("http://localhost:5014/review", {
      code: diff
    });
    return response.data;
  } catch (err) {
    console.error("Python service error:", err.message);
    return null;
  }
}
