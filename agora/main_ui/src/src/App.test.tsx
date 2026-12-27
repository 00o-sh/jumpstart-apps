import { render, screen } from "@testing-library/react";
import { beforeAll, expect, test, vi } from "vitest";
import App from "./App";

beforeAll(() => {
  // jsdom has no layout, so it lacks these two.
  vi.stubGlobal("ResizeObserver", class { observe() {} unobserve() {} disconnect() {} });
  window.matchMedia ??= (query: string) =>
    ({ matches: false, media: query, addEventListener() {}, removeEventListener() {} }) as unknown as MediaQueryList;
  // The other services are not running here.
  vi.stubGlobal("fetch", vi.fn(() => Promise.resolve(new Response("[]"))));
});

test.each(["/", "/storemanager", "/maintenanceworker", "/shopper"])("opens %s", async (path) => {
  window.history.pushState({}, "", path);
  const { container } = render(<App />);
  expect(await screen.findAllByRole("img")).not.toHaveLength(0);
  expect(container).not.toBeEmptyDOMElement();
});
