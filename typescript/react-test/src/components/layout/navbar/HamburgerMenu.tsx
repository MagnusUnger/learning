interface HamburgerMenuProps {
  isOpen: boolean;
  onToggle: () => void;
}

export default function HamburgerMenu({
  isOpen,
  onToggle,
}: HamburgerMenuProps) {
  return (
    <button
      className="hamburger-menu"
      onClick={onToggle}
      aria-label={isOpen ? "Close menu" : "Open menu"}
      aria-expanded={isOpen}
      aria-controls="navbar-menu"
    >
      {isOpen ? "x" : "☰"}
    </button>
  );
}
