module.exports = {
  extends: ['@commitlint/config-conventional'],
  // Temporary for the legacy squash commit; remove once it is included in main.
  ignores: [message => message.startsWith('57937 migrate npm tokens (#930)')],
  rules: {
    'type-enum': [
      2,
      'always',
      ['Fix', 'Update', 'Breaking', 'Docs', 'Build', 'New', 'Upgrade']
    ],
    'type-case': [2, 'always', 'pascal-case']
  }
};
