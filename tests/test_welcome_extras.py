# SPDX-License-Identifier: GPL-3.0-or-later
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import types
import unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'app/welcome'))
import catalog, community, install_optional, shortcuts, model, content

class ExtrasTests(unittest.TestCase):
 def test_vibe_is_optional_and_kooha_keeps_debian_installation(self):
  pages={page[0]:page for page in content.PAGES}
  def actions(page):
   return [key for _,rows in page[4] for _,_,keys in rows for key in keys]
  self.assertIn('vibe',actions(pages['optional']))
  self.assertEqual(sum(actions(page).count('vibe') for page in content.PAGES),1)
  self.assertEqual(model.ACTIONS['vibe'].uri,'https://thewh1teagle.github.io/vibe/')
  self.assertEqual(catalog.plan(['kooha']),{'Debian':['kooha'],'Flathub':[]})
 def test_catalog_plan_rejects_unreviewed_packages_and_deduplicates(self):
  for keys in ([],['--assume-yes'],['krita','krita'],['curl;reboot']):
   with self.assertRaises(ValueError):catalog.plan(keys)
  self.assertEqual(catalog.plan(['docker','krita']),{'Debian':['docker.io','docker-cli','docker-compose'],'Flathub':['org.kde.krita']})
 def test_cancel_installs_nothing_and_apt_failure_stops_flatpak(self):
  with patch('builtins.input',return_value=''),patch.object(install_optional.subprocess,'run') as run:
   self.assertEqual(install_optional.install(['krita']),0);run.assert_not_called()
  with patch('builtins.input',return_value='INSTALAR'),patch.object(install_optional.subprocess,'run',return_value=subprocess.CompletedProcess([],100)) as run:
   self.assertEqual(install_optional.install(['docker','krita'],'es'),1)
   self.assertEqual(run.call_count,1)
 def test_flatpak_remote_is_checked_and_failure_cannot_report_success(self):
  ok=subprocess.CompletedProcess([],0,stdout='mighty-flathub\thttps://dl.flathub.org/repo/\n')
  with patch('builtins.input',return_value='INSTALL'),patch.object(install_optional.subprocess,'run',return_value=ok) as run:
   self.assertEqual(install_optional.install(['krita']),0)
   self.assertEqual(run.call_args_list[-1].args[0],('/usr/bin/flatpak','install','--user','mighty-flathub','org.kde.krita'))
  wrong=subprocess.CompletedProcess([],0,stdout='mighty-flathub\thttps://example.invalid/repo/\n')
  with patch('builtins.input',return_value='INSTALL'),patch.object(install_optional.subprocess,'run',return_value=wrong) as run:
   self.assertEqual(install_optional.install(['krita']),1);self.assertEqual(run.call_count,2)
 def test_installed_means_complete_package_set_not_only_docker_cli(self):
  def runner(argv,**kwargs):
   return subprocess.CompletedProcess(argv,0,stdout=('docker-cli\tinstalled\ngthumb\tinstalled\ngimp\tconfig-files\n' if argv[0]=='dpkg-query' else 'org.kde.krita\n'))
  with patch.object(catalog.shutil,'which',side_effect=lambda x:x):found=catalog.installed_keys(runner)
  self.assertEqual(found,{'krita','gthumb'})
 def test_community_accepts_only_the_enabled_currency_and_network_pairs(self):
  self.assertEqual(set(community.load()['donations']), {'usdc-base', 'usdt-solana'})
  with tempfile.TemporaryDirectory() as tmp:
   p=Path(tmp)/'community.json'
   for donations in ({'usdc-ethereum':'0x' + 'a' * 40},
                     {'usdc-base':'https://example.com'},
                     {'usdt-solana':'0x' + 'a' * 40}):
    p.write_text(json.dumps({'projects':[], 'donations':donations}))
    with self.assertRaises(ValueError):community.load(p)
 def test_shortcuts_are_searchable_in_both_languages(self):
  self.assertTrue(shortcuts.matching('ventana','es'))
  self.assertTrue(any(keys == 'Ctrl + Alt + M' for _, keys, _ in shortcuts.matching('mover archivo','es')))
  self.assertTrue(any(keys == 'Super + D' for _, keys, _ in shortcuts.matching('super+d','en')))
  self.assertTrue(any(keys == 'Super + D' for _, keys, _ in shortcuts.matching('dictar','en')))
  self.assertTrue(shortcuts.matching('GNOME','en'))
  self.assertFalse(shortcuts.matching('not-an-action','en'))
  self.assertEqual(len(shortcuts.matching('', 'es')),len(shortcuts.SHORTCUTS))
if __name__=='__main__':unittest.main()
