import { Component, type ReactNode } from "react";

/** True when this browser/window can create a WebGL context (no GPU driver, remote desktop or a VM may not). */
export function webglAvailable(): boolean {
  try {
    const c = document.createElement("canvas");
    return !!(c.getContext("webgl2") || c.getContext("webgl"));
  } catch {
    return false;
  }
}

/** Keeps a 3D view failure inside the viewer: the rest of the page (statistics, sections, exports) stays usable. */
export class WebglGuard extends Component<{ fallback: ReactNode; children: ReactNode }, { failed: boolean }> {
  state = { failed: !webglAvailable() };

  static getDerivedStateFromError() {
    return { failed: true };
  }

  componentDidCatch(error: unknown) {
    console.warn("3D view disabled:", error);
  }

  render() {
    return this.state.failed ? this.props.fallback : this.props.children;
  }
}
