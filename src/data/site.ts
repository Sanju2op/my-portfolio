export const site = {
  name: 'Sanjay Lagariya',
  role: 'Full-stack developer',
  employer: 'DI Solutions',
  title: 'Sanjay Lagariya — Full-stack developer in Gujarat, India',
  description: 'Portfolio of Sanjay Lagariya, a full-stack developer who builds web apps end to end and steers AI agents like Claude Code from plan to working product. Selected projects and contact details.',
  email: 'sanjay.lagariya.dev@gmail.com',
  github: 'https://github.com/sanju2op',
  linkedin: 'https://linkedin.com/in/sanjay-lagariya',
  resume: 'https://sanju2op.github.io/',
};

export const nav = [
  { label: 'Projects', href: '/#work' },
  { label: 'About', href: '/#about' },
  { label: 'Contact', href: '/#contact' },
];

// DUMMY: replace with the real bio (tracked in Docs/NEEDS.md)
export const bio = [
  'I build web apps end to end. I like starting from a rough idea, sketching the screens, then wiring up the API and the database until it runs. Most of my day-to-day work is React and Next.js on the front and Node.js with MySQL behind it.',
  'Outside work I keep building small projects to try ideas quickly. This site is one of them.',
];

// Do not list RAG, LangChain, LangGraph, vector databases or evals until a live project of the owner uses them.
export const skills: [string, string][] = [
  ['Front end', 'React, Next.js, Flutter, Bootstrap, Tailwind CSS'],
  ['Back end', 'Node.js, Express'],
  ['Databases', 'MongoDB, MySQL'],
  ['Languages', 'JavaScript, TypeScript, Java, Dart, SQL'],
  ['Tools', 'Git, GitHub, Vercel, Linux and hosting (basics)'],
  ['AI agents', 'Claude Code (primary), Codex, Antigravity'],
  ['AI methods', 'Superpowers skills, MCP, spec and plan files in markdown, step-by-step execution, review and testing'],
];

export const howIBuild = [
  { when: 'Step 1', what: 'Requirements in markdown', note: 'I write down what the app must do.' },
  { when: 'Step 2', what: 'A plan', note: 'The plan breaks the work into small tasks.' },
  { when: 'Step 3', what: 'The agent executes in small steps', note: 'Claude Code does one task at a time.' },
  { when: 'Step 4', what: 'I review and test', note: 'I check each step before the next one starts.' },
];

export const timeline = [
  { when: 'Jun 2026 to now', what: 'Full-stack developer, DI Solutions', note: 'React, Next.js, Node.js, MySQL and AI agents' },
  { when: 'Dec 2025 to Jun 2026', what: 'Intern, DI Solutions' },
  { when: '2024 to 2026', what: 'MCA, UTU Bardoli' },
  { when: '2024', what: 'Top 10, Project Spark Codefest', note: 'Inter-college coding event at UTU' },
  { when: 'Jun to Jul 2024', what: 'Intern, Wappzo Infotech', note: 'HTML, CSS, JavaScript and Bootstrap' },
  { when: 'Before that', what: 'BCA, V.S. Patel College, Bilimora', note: 'Finished with 89.10%' },
];
