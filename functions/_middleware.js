// Once the real domain is live, send the bare domain and the pages.dev address to the canonical www site.
// Leave REDIRECT_HOSTS empty while the site is on staging (pages.dev) only.
const CANONICAL = 'www.example.com';           // PLACEHOLDER: real domain with www
const REDIRECT_HOSTS = [];                     // e.g. ['example.com', 'lake-havasu-fence.pages.dev']

export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (REDIRECT_HOSTS.includes(url.hostname)) {
    url.hostname = CANONICAL;
    url.protocol = 'https:';
    url.port = '';
    return Response.redirect(url.toString(), 301);
  }
  return context.next();
}
