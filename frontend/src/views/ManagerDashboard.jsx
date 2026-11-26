
import { useCallback, useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import {
  Layers3,
  LogOut,
  Wallet,
  Receipt,
  Users,
  Percent,
  CheckCircle2,
  XCircle,
  RefreshCw,
  PlusCircle,
} from "lucide-react";
import api from "../services/api";

const money = (value) =>
  new Intl.NumberFormat("es-CO", {
    style: "currency",
    currency: "COP",
    maximumFractionDigits: 0,
  }).format(Number(value || 0));

const today = () => {
  const d = new Date();
  const local = new Date(d.getTime() - d.getTimezoneOffset() * 60000);
  return local.toISOString().slice(0, 10);
};

export default function ManagerDashboard() {
  const navigate = useNavigate();

  const [dashboard, setDashboard] = useState(null);
  const [timesheets, setTimesheets] = useState([]);
  const [invoices, setInvoices] = useState([]);
  const [projects, setProjects] = useState([]);
  const [loading, setLoading] = useState(true);
  const [busyId, setBusyId] = useState(null);
  const [savingInvoice, setSavingInvoice] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");

  const [invoiceForm, setInvoiceForm] = useState({
    proyecto_id: "",
    numero_factura: "",
    monto_facturado: "",
    fecha_emision: today(),
  });

  const loadData = useCallback(async () => {
    try {
      const [dashboardRes, timesheetsRes, invoicesRes, projectsRes] =
        await Promise.all([
          api.get("/manager/dashboard"),
          api.get("/timesheets"),
          api.get("/invoices"),
          api.get("/projects"),
        ]);

      setDashboard(dashboardRes.data);
      setTimesheets(timesheetsRes.data);
      setInvoices(invoicesRes.data);
      setProjects(projectsRes.data);
      setError("");
      return true;
    } catch (err) {
      setError(
        typeof err.response?.data?.detail === "string"
          ? err.response.data.detail
          : "No fue posible cargar la información del Manager."
      );
      return false;
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadData();
  }, [loadData]);

  function logout() {
    sessionStorage.removeItem("bizlayers_token");
    sessionStorage.removeItem("bizlayers_role");
    navigate("/login", { replace: true });
  }

  async function updateStatus(id, status) {
    setError("");
    setMessage("");
    setBusyId(id);

    try {
      await api.patch(`/timesheets/${id}/status`, {
        estado_aprobacion: status,
      });

      const refreshed = await loadData();

      if (refreshed) {
        setMessage(`Reporte #${id} actualizado a ${status}.`);
      }
    } catch (err) {
      setError(
        typeof err.response?.data?.detail === "string"
          ? err.response.data.detail
          : "No fue posible actualizar el reporte."
      );
    } finally {
      setBusyId(null);
    }
  }

  async function createInvoice(event) {
    event.preventDefault();
    setError("");
    setMessage("");

    const amount = Number(invoiceForm.monto_facturado);

    if (
      !invoiceForm.proyecto_id ||
      !invoiceForm.numero_factura.trim() ||
      !invoiceForm.fecha_emision ||
      !Number.isFinite(amount) ||
      amount <= 0
    ) {
      setError("Completa los datos de facturación correctamente.");
      return;
    }

    setSavingInvoice(true);

    try {
      await api.post("/invoices", {
        proyecto_id: Number(invoiceForm.proyecto_id),
        numero_factura: invoiceForm.numero_factura.trim(),
        monto_facturado: amount,
        fecha_emision: invoiceForm.fecha_emision,
        estado_pago: "Pendiente",
      });

      setInvoiceForm({
        proyecto_id: "",
        numero_factura: "",
        monto_facturado: "",
        fecha_emision: today(),
      });

      const refreshed = await loadData();

      if (refreshed) {
        setMessage("Factura registrada correctamente.");
      }
    } catch (err) {
      setError(
        typeof err.response?.data?.detail === "string"
          ? err.response.data.detail
          : "No fue posible registrar la factura."
      );
    } finally {
      setSavingInvoice(false);
    }
  }

  const pending = timesheets.filter(
    (item) => item.estado_aprobacion === "Pendiente"
  );

  const projectName = (id) =>
    projects.find((p) => Number(p.id) === Number(id))
      ?.nombre_proyecto || `Proyecto #${id}`;

  const assignedProject = (invoice) =>
    projectName(invoice.proyecto_id);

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
          <h1>Panel del Project Manager</h1>
          <p>Gestión financiera, aprobaciones y facturación</p>
        </div>

        {error && (
          <p className="login-error" role="alert">{error}</p>
        )}

        {message && (
          <p className="form-success" role="status">{message}</p>
        )}

        <button
          className="manager-action"
          onClick={loadData}
          disabled={loading}
          type="button"
        >
          <RefreshCw size={17} />
          Actualizar información
        </button>

        {loading ? (
          <p>Cargando información del ERP...</p>
        ) : (
          <>
            <div className="kpi-grid">
              <div className="kpi-card">
                <Wallet />
                <p>Presupuesto total</p>
                <h2>{money(dashboard?.presupuesto_total)}</h2>
              </div>

              <div className="kpi-card">
                <Receipt />
                <p>Total facturado</p>
                <h2>{money(dashboard?.total_facturado)}</h2>
              </div>

              <div className="kpi-card">
                <Users />
                <p>Costo de nómina</p>
                <h2>{money(dashboard?.total_gastado_nomina)}</h2>
              </div>

              <div className="kpi-card">
                <Percent />
                <p>Facturación cobrada</p>
                <h2>
                  {Number(
                    dashboard?.porcentaje_facturas_cobradas || 0
                  ).toFixed(1)}%
                </h2>
              </div>
            </div>

            <section className="dashboard-panel">
              <h2>Aprobación de horas</h2>
              <p>
                Reportes pendientes de revisión:{" "}
                <strong>{pending.length}</strong>
              </p>

              <div className="table-scroll">
                <table className="erp-table">
                  <thead>
                    <tr>
                      <th>ID</th>
                      <th>Asignación</th>
                      <th>Fecha</th>
                      <th>Horas</th>
                      <th>Actividades</th>
                      <th>Acciones</th>
                    </tr>
                  </thead>

                  <tbody>
                    {pending.map((item) => (
                      <tr key={item.id}>
                        <td>{item.id}</td>
                        <td>#{item.asignacion_id}</td>
                        <td>{item.fecha_gasto}</td>
                        <td>{item.horas_trabajadas}</td>
                        <td>{item.descripcion_tareas}</td>
                        <td>
                          <div className="manager-actions">
                            <button
                              className="manager-action"
                              disabled={busyId !== null}
                              onClick={() =>
                                updateStatus(item.id, "Aprobado")
                              }
                            >
                              <CheckCircle2 size={16} />
                              Aprobar
                            </button>

                            <button
                              className="manager-action danger"
                              disabled={busyId !== null}
                              onClick={() =>
                                updateStatus(item.id, "Rechazado")
                              }
                            >
                              <XCircle size={16} />
                              Rechazar
                            </button>
                          </div>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              {pending.length === 0 && (
                <p>No hay reportes pendientes de aprobación.</p>
              )}
            </section>

            <section className="dashboard-panel">
              <h2>Historial de reportes de horas</h2>

              <div className="table-scroll">
                <table className="erp-table">
                  <thead>
                    <tr>
                      <th>ID</th>
                      <th>Asignación</th>
                      <th>Fecha</th>
                      <th>Horas</th>
                      <th>Estado</th>
                    </tr>
                  </thead>

                  <tbody>
                    {timesheets.map((item) => (
                      <tr key={item.id}>
                        <td>{item.id}</td>
                        <td>#{item.asignacion_id}</td>
                        <td>{item.fecha_gasto}</td>
                        <td>{item.horas_trabajadas}</td>
                        <td>
                          <span
                            className={`status-badge ${item.estado_aprobacion.toLowerCase()}`}
                          >
                            {item.estado_aprobacion}
                          </span>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </section>

            <section className="dashboard-panel">
              <h2>Facturación</h2>

              <div className="table-scroll">
                <table className="erp-table">
                  <thead>
                    <tr>
                      <th>Factura</th>
                      <th>Proyecto</th>
                      <th>Fecha</th>
                      <th>Monto</th>
                      <th>Estado</th>
                    </tr>
                  </thead>

                  <tbody>
                    {invoices.map((invoice) => (
                      <tr key={invoice.id}>
                        <td>{invoice.numero_factura}</td>
                        <td>{assignedProject(invoice)}</td>
                        <td>{invoice.fecha_emision}</td>
                        <td>{money(invoice.monto_facturado)}</td>
                        <td>
                          <span
                            className={`status-badge ${
                              invoice.estado_pago === "Pagada"
                                ? "aprobado"
                                : "pendiente"
                            }`}
                          >
                            {invoice.estado_pago}
                          </span>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              {invoices.length === 0 && (
                <p>No hay facturas registradas.</p>
              )}
            </section>

            <section className="dashboard-panel">
              <h2>Registrar factura</h2>
              <p>
                Registra una factura después de validar los
                servicios facturables del proyecto.
              </p>

              <form
                className="timesheet-form"
                onSubmit={createInvoice}
              >
                <label htmlFor="invoice-project">
                  Proyecto
                </label>
                <select
                  id="invoice-project"
                  required
                  value={invoiceForm.proyecto_id}
                  onChange={(e) =>
                    setInvoiceForm({
                      ...invoiceForm,
                      proyecto_id: e.target.value,
                    })
                  }
                >
                  <option value="">Selecciona un proyecto</option>
                  {projects.map((project) => (
                    <option key={project.id} value={project.id}>
                      {project.nombre_proyecto}
                    </option>
                  ))}
                </select>

                <label htmlFor="invoice-number">
                  Número de factura
                </label>
                <input
                  className="manager-input"
                  id="invoice-number"
                  type="text"
                  required
                  maxLength={50}
                  placeholder="Ejemplo: FAC-2026-002"
                  value={invoiceForm.numero_factura}
                  onChange={(e) =>
                    setInvoiceForm({
                      ...invoiceForm,
                      numero_factura: e.target.value,
                    })
                  }
                />

                <label htmlFor="invoice-amount">
                  Monto facturado (COP)
                </label>
                <input
                  className="manager-input"
                  id="invoice-amount"
                  type="number"
                  min="0.01"
                  step="0.01"
                  required
                  value={invoiceForm.monto_facturado}
                  onChange={(e) =>
                    setInvoiceForm({
                      ...invoiceForm,
                      monto_facturado: e.target.value,
                    })
                  }
                />

                <label htmlFor="invoice-date">
                  Fecha de emisión
                </label>
                <input
                  className="manager-input"
                  id="invoice-date"
                  type="date"
                  required
                  value={invoiceForm.fecha_emision}
                  onChange={(e) =>
                    setInvoiceForm({
                      ...invoiceForm,
                      fecha_emision: e.target.value,
                    })
                  }
                />

                <button type="submit" disabled={savingInvoice}>
                  <PlusCircle size={18} />
                  {savingInvoice
                    ? "Guardando factura..."
                    : "Registrar factura"}
                </button>
              </form>
            </section>
          </>
        )}
      </section>
    </main>
  );
}
