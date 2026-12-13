# SPDX-License-Identifier: GPL-3.0-or-later
"""Check that user toggles change only DING options and retain other extensions."""
import importlib.util
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('desktop_icons',ROOT/'app/welcome/desktop_icons.py')
icons=importlib.util.module_from_spec(spec);spec.loader.exec_module(icons)
class Settings:
 def __init__(self,**values):self.values=values;self.locked=set();self.saved=None
 def is_writable(self,key):return key not in self.locked
 def get_boolean(self,key):return self.values.get(key,False)
 def get_strv(self,key):return list(self.values.get(key,[]))
 def set_boolean(self,key,value):self.values[key]=value;return True
 def set_strv(self,key,value):self.values[key]=list(value);return True
 def delay(self):self.saved=dict(self.values)
 def apply(self):self.saved=None
 def revert(self):self.values=self.saved;self.saved=None
class DesktopIcons(unittest.TestCase):
 def test_shell_refusal_does_not_change_preferences(self):
  shell=Settings(**{'enabled-extensions':['keep']});desktop=Settings(**{'show-home':False})
  before=(dict(shell.values),dict(desktop.values))
  def unavailable():raise ValueError('missing')
  with self.assertRaisesRegex(ValueError,'missing'):
   icons.set_visible(desktop,shell,'show-home',True,unavailable)
  self.assertEqual((shell.values,desktop.values),before)
 def test_each_flag_enables_ding_preserving_other_extensions(self):
  for key in icons.KEYS:
   with self.subTest(key=key):
    desktop=Settings(unrelated=True);shell=Settings(**{'enabled-extensions':['keep'],'disabled-extensions':[icons.EXTENSION,'other']})
    icons.set_visible(desktop,shell,key,True)
    self.assertEqual(desktop.values,{'unrelated':True,key:True})
    self.assertEqual(shell.get_strv('enabled-extensions'),['keep',icons.EXTENSION])
    self.assertEqual(shell.get_strv('disabled-extensions'),['other'])
    icons.set_visible(desktop,shell,key,True)
    self.assertEqual(shell.get_strv('enabled-extensions').count(icons.EXTENSION),1)
 def test_hiding_one_icon_keeps_extension_for_other_files_and_live_installer(self):
  shell=Settings(**{'enabled-extensions':['keep',icons.EXTENSION]});desktop=Settings(**{'show-home':True})
  icons.set_visible(desktop,shell,'show-home',False)
  self.assertFalse(desktop.get_boolean('show-home'));self.assertEqual(shell.get_strv('enabled-extensions'),['keep',icons.EXTENSION])
 def test_global_disable_or_locked_settings_leave_preferences_untouched(self):
  for blocked in ('global','shell-key','desktop-key'):
   with self.subTest(blocked=blocked):
    shell=Settings(**{'enabled-extensions':['keep'],'disable-user-extensions':blocked=='global'});desktop=Settings()
    if blocked=='shell-key':shell.locked.add('enabled-extensions')
    if blocked=='desktop-key':desktop.locked.add('show-home')
    before=(dict(shell.values),dict(desktop.values))
    with self.assertRaises(ValueError):icons.set_visible(desktop,shell,'show-home',True)
    self.assertEqual((shell.values,desktop.values),before)
 def test_unknown_keys_and_non_booleans_are_rejected(self):
  for key,value in [('other',True),('show-home','true')]:
   with self.assertRaises(ValueError):icons.set_visible(Settings(),Settings(),key,value)
if __name__=='__main__':unittest.main()
