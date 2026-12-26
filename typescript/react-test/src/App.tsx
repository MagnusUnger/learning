import { useState } from 'react';

import type {Page} from "./types/navigation";

import Navbar from "./components/layout/navbar/Navbar";

import Home from "./pages/Home.tsx";
import Pages from "./pages/Pages.tsx";
import Components from "./pages/Components.tsx";


function App() {
  const [activePage, setActivePage] = useState<Page>("Home");

  return (
      <>
        <Navbar
            activePage={activePage}
            onNavigate={setActivePage}
            onLogin={() => alert("Login clicked!")}
        />
      <main>
        {activePage === "Home" && <Home />}
        {activePage === "Pages" && <Pages />}
        {activePage === "Components" && <Components />}
      </main>
      </>
  );
}

export default App
