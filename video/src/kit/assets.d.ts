// Shared build file, copied in from a toolkit: an edit made here is lost at the next update.
/** Files the bundler imports as URLs (see brand.ts). */
declare module "*.png" {
  const url: string;
  export default url;
}
declare module "*.ttf" {
  const url: string;
  export default url;
}
