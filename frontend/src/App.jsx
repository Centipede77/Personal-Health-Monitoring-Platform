import { useState } from "react";
import Login from "./Login";
import Dashboard from "./Dashboard";

function App() {
  const [isAuth, setIsAuth] = useState(!!localStorage.getItem("token"));

  if (!isAuth) {
    return <Login onLogin={() => setIsAuth(true)} />;
  }

  return (
    <Dashboard
      onLogout={() => {
        localStorage.removeItem("token");
        setIsAuth(false);
      }}
    />
  );
}

export default App;