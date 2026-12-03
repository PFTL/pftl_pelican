// Canonical host is www.pythonforthelab.com. Any other host (the apex) gets a
// 301 to the same path and query on www; everything else is served from the
// static assets built by Pelican.
const CANONICAL_HOST = 'www.pythonforthelab.com';

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname !== CANONICAL_HOST) {
      url.hostname = CANONICAL_HOST;
      url.protocol = 'https:';
      return Response.redirect(url.toString(), 301);
    }
    return env.ASSETS.fetch(request);
  },
};
