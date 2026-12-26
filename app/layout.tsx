import "./globals.css";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Zaid Ali | Software Developer, Projects and Writing",
  description: "Software developer with 4.5 years of experience. Explore Zaid Ali’s production engineering, independent projects, and technical writing.",
  metadataBase: new URL("https://zaidali.dev"),
  openGraph: {
    title: "Zaid Ali | Software Developer, Projects and Writing",
    description: "Production software, independent projects in identity and financial data, and lessons shared with the developer community.",
    type: "website",
  },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return <html lang="en"><body>{children}</body></html>;
}
