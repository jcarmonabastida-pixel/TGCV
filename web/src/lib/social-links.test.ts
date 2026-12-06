import { describe, expect, it } from 'vitest';
import { selectSocialChannels, type SocialChannel } from './social-links';

const github: SocialChannel = {
  platform: 'github',
  href: 'https://github.com/example',
};

const linkedin: SocialChannel = {
  platform: 'linkedin',
  href: 'https://www.linkedin.com/company/example',
};

describe('selectSocialChannels', () => {
  it('does not expose placeholders in production', () => {
    expect(selectSocialChannels([], false)).toEqual({
      preview: false,
      items: [],
    });
  });

  it('provides placeholders in development without active channels', () => {
    expect(selectSocialChannels([], true)).toEqual({
      preview: true,
      items: [
        { platform: 'linkedin', href: '' },
        { platform: 'github', href: '' },
        { platform: 'youtube', href: '' },
      ],
    });
  });

  it('preserves active HTTPS channels', () => {
    expect(selectSocialChannels([github, linkedin], false)).toEqual({
      preview: false,
      items: [github, linkedin],
    });
  });

  it('excludes empty links', () => {
    expect(selectSocialChannels([{ platform: 'github', href: '' }], false)).toEqual({
      preview: false,
      items: [],
    });
  });

  it('excludes HTTP links', () => {
    expect(
      selectSocialChannels([{ platform: 'github', href: 'http://github.com/example' }], false),
    ).toEqual({
      preview: false,
      items: [],
    });
  });

  it('excludes links containing whitespace', () => {
    expect(
      selectSocialChannels([{ platform: 'github', href: 'https://github.com/ex ample' }], false),
    ).toEqual({
      preview: false,
      items: [],
    });
  });

  it('retains only accepted channels in a mixed configuration', () => {
    expect(
      selectSocialChannels([github, { platform: 'youtube', href: '' }, linkedin], false),
    ).toEqual({
      preview: false,
      items: [github, linkedin],
    });
  });

  it('does not provide placeholders when development has active channels', () => {
    expect(selectSocialChannels([github], true)).toEqual({
      preview: false,
      items: [github],
    });
  });
});
