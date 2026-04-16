import data from './navigaatio.yaml';

export interface NavChild {
  label: string;
  href: string;
}

export interface NavItem {
  label: string;
  href: string;
  children: NavChild[];
}

export const menuItems: NavItem[] = data.menuItems;
