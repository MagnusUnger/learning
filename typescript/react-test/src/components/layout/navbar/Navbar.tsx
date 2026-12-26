import { useState } from "react";

import type { Page } from "../../../types/navigation";

import NavLinks from "./NavLinks";
import HamburgerMenu from "./HamburgerMenu";
import LoginButton from "./LoginButton";

import logo from "../../../assets/logo.png";

import "./Navbar.css";

interface NavbarProps {
  activePage: Page;
  onNavigate: (page: Page) => void;
  onLogin: () => void;
}

export default function Navbar({
  activePage,
  onNavigate,
  onLogin,
}: NavbarProps) {
  const [isOpen, setIsOpen] = useState(false);

  function handleNavigate(page: Page) {
    onNavigate(page);
    setIsOpen(false);
  }

  return (
    <header className="navbar">
      <img className="navbar- logo" src={logo} alt="Project-logo" />
      <HamburgerMenu
        isOpen={isOpen}
        onToggle={() => setIsOpen((previous) => !previous)}
      />
      <div id="navbar-menu" className={`navbar-menu ${isOpen ? "open" : ""}`}>
        <NavLinks activePage={activePage} onNavigate={handleNavigate} />
        <LoginButton
          onLogin={() => {
            setIsOpen(false);
            onLogin();
          }}
        />
      </div>
    </header>
  );
}
