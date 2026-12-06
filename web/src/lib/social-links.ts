export type Platform = 'linkedin' | 'github' | 'youtube';

export interface SocialChannel {
  platform: Platform;
  href: string;
}

export function selectSocialChannels(channels: SocialChannel[], development: boolean) {
  const activeChannels = channels.filter((channel) => /^https:\/\/[^\s]+$/.test(channel.href));

  const preview = development && activeChannels.length === 0;

  const items = preview
    ? (['linkedin', 'github', 'youtube'] as Platform[]).map((platform) => ({
        platform,
        href: '',
      }))
    : activeChannels;

  return { preview, items };
}
