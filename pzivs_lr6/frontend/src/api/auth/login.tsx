import type { IFormAuth, LoginResult } from "../../interfaces/forms";

export const login = async (payload: IFormAuth): Promise<LoginResult> => {
  const url = import.meta.env.VITE_API_URL;

  try {
    const res = await fetch(`${url}/api/auth/login`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        login: payload.username,
        password: payload.password,
      }),
    });

    let body: { status?: string; message?: string } | null = null;

    try {
      body = (await res.json()) as { status?: string; message?: string };
    } catch {
      body = null;
    }

    if (res.status === 200 && body?.status === "ok") {
      return {
        status: res.status,
        message: "Logged in",
      };
    }

    return {
      status: res.status,
      error: body?.message || "Something went wrong!",
    };
  } catch (e) {
    const message = e instanceof Error ? e.message : "Something went wrong!";

    return { error: message, status: 400 };
  }
};