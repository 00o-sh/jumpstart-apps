import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import axios from "axios";
import { MemoryRouter } from "react-router";
import { expect, test, vi } from "vitest";
import ProductsPage from "./pages/ProductsPage";
import { GlobalProvider } from "./providers/GlobalContext";

test("lists the products and deletes one after confirmation", async () => {
    const products = [
        { id: 1, name: "Green Apple", price: 1.5, description: "Crisp", photoPath: "", stock: 10 },
        { id: 2, name: "Baguette", price: 2.25, description: "Fresh", photoPath: "", stock: 4 },
    ];
    vi.spyOn(axios, "get").mockResolvedValue({ data: products });
    const remove = vi.spyOn(axios, "delete").mockResolvedValue({});

    render(
        <GlobalProvider>
            <MemoryRouter>
                <ProductsPage />
            </MemoryRouter>
        </GlobalProvider>
    );

    expect(await screen.findByDisplayValue("Green Apple")).toBeInTheDocument();
    fireEvent.click(screen.getAllByRole("button", { name: "Delete" })[0]);
    expect(await screen.findByText("Are you sure you want to delete this product?")).toBeInTheDocument();
    fireEvent.click(screen.getByText("Delete"));

    await waitFor(() => expect(screen.queryByDisplayValue("Green Apple")).not.toBeInTheDocument());
    expect(remove).toHaveBeenCalledWith("/api/products/1");
    expect(screen.getByDisplayValue("Baguette")).toBeInTheDocument();
});
