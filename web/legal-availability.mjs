// Single source of availability for legal drafts and navigation.
// Production stays closed until the legal corpus is approved.
export const legalAvailable = process.argv.includes('dev');

// Keep contextual labels readable without linking to excluded draft routes.
export function remarkLegalAvailability() {
  return (tree) => {
    if (legalAvailable) return;
    function visit(node) {
      if (!Array.isArray(node.children)) return;
      node.children = node.children.flatMap(child => {
        if (child.type === 'link' && /^\/(?:en\/)?library\/legal\//.test(child.url)) return child.children;
        visit(child);
        return [child];
      });
    }
    visit(tree);
  };
}
