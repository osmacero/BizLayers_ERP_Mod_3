
import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import {
  Layers3,
  LogOut,
  BriefcaseBusiness,
  Clock3,
  CheckCircle2,
} from "lucide-react";
import api from "../services/api";

import TimesheetForm from "../components/TimesheetForm";

export default function ConsultantDashboard() {
  const navigate = useNavigate();
  const [projects, setProjects] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  
async function loadProjects() {
  try {
    const response = await api.get("/consultor/mis-proyectos");
    setProjects(response.data);
    setError("");
  } catch (err) {
    setError(
      err.response?.data?.detail ||
      "No fue posible cargar los proyectos."
    );
  } finally {
    setLoading(false);
  }
}

useEffect(() => {
  loadProjects();
}, []);


  function logout() {
    sessionStorage.removeItem("bizlayers_token");
    sessionStorage.removeItem("bizlayers_role");
    navigate("/login", { replace: true });
  }

  const totalAssigned = projects.reduce(
    (sum, project) => sum + project.horas_asignadas,
    0
  );

  const totalReported = projects.reduce(
    (sum, project) => sum + project.horas_reportadas,
    0
  );

  const reports = projects.flatMap((project) =>
    project.reportes.map((report) => ({
      ...report,
      nombre_proyecto: project.nombre_proyecto,
    }))
  );

  const approvedHours = reports
    .filter((report) => report.estado_aprobacion === "Aprobado")
    .reduce((sum, report) => sum + report.horas_trabajadas, 0);

  return (
    <main className="dashboard-page">
      <header className="dashboard-header">
        <div className="dashboard-brand">
          <Layers3 size={27} />
          <span>BizLayers ERP</span>
        </div>

        <button className="logout-button" onClick={logout}>
          <LogOut size={18} />
          Cerrar sesión
        </button>
      </header>

      <section className="dashboard-content">
        <div className="dashboard-heading">
          <h1>Panel del Consultor</h1>
          <p>Mis proyectos, productividad y horas trabajadas</p>
        </div>

        {loading && <p>Cargando proyectos...</p>}

        {error && <p className="login-error">{error}</p>}

        {!loading && !error && (
          <>
            <div className="kpi-grid">
              <div className="kpi-card">
                <BriefcaseBusiness />
                <p>Proyectos asignados</p>
                <h2>{projects.length}</h2>
              </div>

              <div className="kpi-card">
                <Clock3 />
                <p>Horas asignadas</p>
                <h2>{totalAssigned}</h2>
              </div>

              <div className="kpi-card">
                <Clock3 />
                <p>Horas reportadas</p>
                <h2>{totalReported}</h2>
              </div>

              <div className="kpi-card">
                <CheckCircle2 />
                <p>Horas aprobadas</p>
                <h2>{approvedHours}</h2>
              </div>
            </div>

            <TimesheetForm
              projects={projects}
              onSaved={loadProjects}
            />

            <section className="dashboard-panel">
              <h2>Mis proyectos</h2>

              {projects.length === 0 ? (
                <p>No tienes proyectos asignados.</p>
              ) : (
                <div className="table-scroll">
                  <table className="erp-table">
                    <thead>
                      <tr>
                        <th>Proyecto</th>
                        <th>Estado</th>
                        <th>Horas asignadas</th>
                        <th>Horas reportadas</th>
                      </tr>
                    </thead>
                    <tbody>
                      {projects.map((project) => (
                        <tr key={project.asignacion_id}>
                          <td>{project.nombre_proyecto}</td>
                          <td>{project.estado_proyecto}</td>
                          <td>{project.horas_asignadas}</td>
                          <td>{project.horas_reportadas}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </section>

            <section className="dashboard-panel">
              <h2>Historial de horas</h2>

              <div className="table-scroll">
                <table className="erp-table">
                  <thead>
                    <tr>
                      <th>Fecha</th>
                      <th>Proyecto</th>
                      <th>Horas</th>
                      <th>Descripción</th>
                      <th>Estado</th>
                    </tr>
                  </thead>
                  <tbody>
                    {reports.map((report) => (
                      <tr key={report.id}>
                        <td>{report.fecha_gasto}</td>
                        <td>{report.nombre_proyecto}</td>
                        <td>{report.horas_trabajadas}</td>
                        <td>{report.descripcion_tareas}</td>
                        <td>
                          <span
                            className={`status-badge ${report.estado_aprobacion.toLowerCase()}`}
                          >
                            {report.estado_aprobacion}
                          </span>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              {reports.length === 0 && (
                <p>No hay horas reportadas.</p>
              )}
            </section>
          </>
        )}
      </section>
    </main>
  );
}
