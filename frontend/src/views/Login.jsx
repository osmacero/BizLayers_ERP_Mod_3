
import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { LockKeyhole, Mail, LogIn, Layers3 } from "lucide-react";
import api from "../services/api";

export default function Login() {
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleSubmit(event) {
    event.preventDefault();
    setError("");
    setLoading(true);

    try {
      // 1. Autenticación
      const response = await api.post("/auth/login", {
        email,
        password,
      });

      const { access_token } = response.data;

      if (!access_token) {
        throw new Error("El servidor no devolvió un token.");
      }

      sessionStorage.setItem("bizlayers_token", access_token);

      // 2. Consultar usuario y rol
      const userResponse = await api.get("/auth/me");
      const user = userResponse.data;

      if (!["manager", "consultor"].includes(user.rol)) {
        throw new Error("Rol de usuario no reconocido.");
      }

      sessionStorage.setItem("bizlayers_role", user.rol);

      // 3. Navegación según rol
      navigate(
        user.rol === "manager" ? "/manager" : "/consultor",
        { replace: true }
      );
    } catch (err) {
      sessionStorage.removeItem("bizlayers_token");
      sessionStorage.removeItem("bizlayers_role");

      setError(
        err.response?.data?.detail ||
          err.message ||
          "No fue posible iniciar sesión."
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="login-page">
      <section className="login-card">
        <div className="brand-icon">
          <Layers3 size={32} />
        </div>

        <h1>BizLayers ERP</h1>
        <p className="login-subtitle">
          Gestión inteligente de proyectos y consultoría
        </p>

        <h2>Iniciar sesión</h2>

        <form onSubmit={handleSubmit}>
          <label htmlFor="email">Correo electrónico</label>
          <div className="input-wrapper">
            <Mail size={18} />
            <input
              id="email"
              type="email"
              value={email}
              onChange={(event) => setEmail(event.target.value)}
              placeholder="usuario@empresa.com"
              required
            />
          </div>

          <label htmlFor="password">Contraseña</label>
          <div className="input-wrapper">
            <LockKeyhole size={18} />
            <input
              id="password"
              type="password"
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              placeholder="Ingresa tu contraseña"
              required
            />
          </div>

          {error && <p className="login-error">{error}</p>}

          <button type="submit" disabled={loading}>
            <LogIn size={18} />
            {loading ? "Ingresando..." : "Ingresar"}
          </button>
        </form>

        <p className="login-footer">
          BizLayers ERP · Python Full Stack Developer
        </p>
      </section>
    </main>
  );
}
