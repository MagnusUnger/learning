import type { Page } from "../../../types/navigation";

interface NavLinksProps {
    activePage: Page;
    onNavigate: (page: Page) => void;
}

const pages: Page[] = ["Home", "Pages", "Components"];

export default function NavLinks({
    activePage,
    onNavigate,
}: NavLinksProps) {
    return (
        <nav className="nav-links" aria-label="Main navigation">
        {pages.map((page) => (
            <button
            key={page}
            className={`nav-link ${
                activePage === page ? "active" : ""
            }`}
            aria-current={
                activePage === page ? "page" : undefined
            }
            onClick={() => onNavigate(page)}
            >
            {page}
            </button>
        ))}
        </nav>
    );
}
