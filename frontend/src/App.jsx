import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import Login from "./views/Login";
import ConsultantDashboard from "./views/ConsultantDashboard";
import ManagerDashboard from "./views/ManagerDashboard";

function ProtectedRoute({ children, role }) {
  const token = sessionStorage.getItem("bizlayers_token");
  const userRole = sessionStorage.getItem("bizlayers_role");

  if (!token) {
    return <Navigate to="/login" replace />;
  }

  if (userRole !== role) {
    return <Navigate to="/login" replace />;
  }

  return children;
}

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={<Login />} />

        <Route
          path="/manager"
          element={
            <ProtectedRoute role="manager">
              <ManagerDashboard />
            </ProtectedRoute>
          }
        />

        <Route
          path="/consultor"
          element={
            <ProtectedRoute role="consultor">
              <ConsultantDashboard />
            </ProtectedRoute>
          }
        />

        <Route path="*" element={<Navigate to="/login" replace />} />
      </Routes>
    </BrowserRouter>
  );
}
