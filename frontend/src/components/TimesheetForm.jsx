
import { useState } from "react";
import { CalendarDays, Clock3, Save } from "lucide-react";
import api from "../services/api";

export default function TimesheetForm({ projects, onSaved }) {
  const [assignmentId, setAssignmentId] = useState("");
  const [date, setDate] = useState(
    new Date().toLocaleDateString("en-CA")
  );
  const [hours, setHours] = useState("");
  const [description, setDescription] = useState("");
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  async function handleSubmit(event) {
    event.preventDefault();
    setMessage("");
    setError("");

    if (!assignmentId) {
      setError("Selecciona un proyecto.");
      return;
    }

    const hoursNumber = Number(hours);

    if (
      !Number.isInteger(hoursNumber) ||
      hoursNumber < 1 ||
      hoursNumber > 12
    ) {
      setError("Debes registrar entre 1 y 12 horas.");
      return;
    }

    setLoading(true);

    try {
      await api.post("/timesheets", {
        asignacion_id: Number(assignmentId),
        fecha_gasto: date,
        horas_trabajadas: hoursNumber,
        descripcion_tareas: description.trim(),
      });

      setMessage("Reporte de horas registrado correctamente.");
      setHours("");
      setDescription("");

      if (onSaved) {
        await onSaved();
      }
    } catch (err) {
      setError(
        typeof err.response?.data?.detail === "string"
          ? err.response.data.detail
          : "No fue posible registrar las horas."
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="dashboard-panel">
      <h2>Registrar horas trabajadas</h2>
      <p>Registra las actividades realizadas en tus proyectos.</p>

      <form className="timesheet-form" onSubmit={handleSubmit}>
        <label htmlFor="assignment">Proyecto asignado</label>
        <select
          id="assignment"
          value={assignmentId}
          onChange={(event) => setAssignmentId(event.target.value)}
          required
        >
          <option value="">Selecciona un proyecto</option>
          {projects.map((project) => (
            <option
              key={project.asignacion_id}
              value={project.asignacion_id}
            >
              {project.nombre_proyecto}
            </option>
          ))}
        </select>

        <label htmlFor="date">Fecha de trabajo</label>
        <div className="form-input-icon">
          <CalendarDays size={18} />
          <input
            id="date"
            type="date"
            value={date}
            onChange={(event) => setDate(event.target.value)}
            required
          />
        </div>

        <label htmlFor="hours">Horas trabajadas</label>
        <div className="form-input-icon">
          <Clock3 size={18} />
          <input
            id="hours"
            type="number"
            min="1"
            max="12"
            step="1"
            value={hours}
            onChange={(event) => setHours(event.target.value)}
            required
          />
        </div>

        <label htmlFor="description">Descripción de actividades</label>
        <textarea
          id="description"
          rows="4"
          minLength={5}
          value={description}
          onChange={(event) => setDescription(event.target.value)}
          placeholder="Describe las tareas y entregables realizados..."
          required
        />

        {error && <p className="login-error">{error}</p>}

        {message && (
          <p className="form-success" role="status">{message}</p>
        )}

        <button type="submit" disabled={loading}>
          <Save size={18} />
          {loading ? "Guardando..." : "Registrar horas"}
        </button>
      </form>
    </section>
  );
}
