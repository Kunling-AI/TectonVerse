"use client";
import Link from "next/link";
import type { ComponentProps, MouseEventHandler } from "react";

type SafeLinkProps = Omit<ComponentProps<typeof Link>, "onClick"> & { onClick?: MouseEventHandler<HTMLAnchorElement> };

export function SafeLink({ href, onClick, ...props }: SafeLinkProps) {
  const navigate: MouseEventHandler<HTMLAnchorElement> = (event) => {
    onClick?.(event);
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const target = event.currentTarget;
    if (target.target && target.target !== "_self") return;
    event.preventDefault();
    window.location.assign(target.href);
  };
  return <Link href={href} prefetch={false} onClick={navigate} {...props}/>;
}
