import manual from '../data/publications.json';
import synced from '../data/synced-publications.json';

function escapeXml(value) {
  return String(value ?? '').replace(/[&<>"']/g, (char) => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&apos;'
  })[char]);
}

export async function GET() {
  const publications = [...manual.publications, ...synced]
    .sort((a, b) => b.year - a.year)
    .slice(0, 25);
  const items = publications.map((paper) => `
    <item>
      <title>${escapeXml(paper.title)}</title>
      <link>${escapeXml(paper.url)}</link>
      <guid isPermaLink="true">${escapeXml(paper.url)}</guid>
      <description>${escapeXml(`${paper.type} · ${paper.year} · ${paper.venue}`)}</description>
    </item>`).join('');
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
  <rss version="2.0">
    <channel>
      <title>Shubham Gade — Publications</title>
      <link>https://shubham-anil-gade.github.io/publications/</link>
      <description>Journal articles and book chapters by Shubham Gade.</description>
      <language>en</language>
      ${items}
    </channel>
  </rss>`;
  return new Response(xml, { headers: { 'Content-Type': 'application/rss+xml; charset=utf-8' } });
}
