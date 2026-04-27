Name:           ttembed
Version:        1.1
Release:        1%{?dist}
Summary:        Remove embedding limitations from TrueType fonts
Summary(ru):    Снятие ограничений на встраивание TrueType-шрифтов

License:        Unlicense
URL:            https://github.com/hisdeedsaredust/ttembed
Source0:        https://github.com/hisdeedsaredust/ttembed/archive/v%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make

%description
Remove embedding limitations from TrueType/OpenType fonts by setting the fsType
field in the OS/2 table to zero.

%description -l ru
Снимает ограничения на встраивание TrueType/OpenType шрифтов, устанавливая поле
fsType в таблице OS/2 в ноль.

%prep
%autosetup -n %{name}-%{version}

%build
%set_build_flags
%make_build

%install
%{__install} -D -p -m 0755 %{name} %{buildroot}%{_bindir}/%{name}
%{__install} -D -p -m 0644 %{name}.1 %{buildroot}%{_mandir}/man1/%{name}.1

%check
# RU: Smoke-тест: утилита должна отвергать не-шрифт.
# EN: Smoke test: the tool must reject a non-font input.
echo 'not a font' > test
if [ "$(./ttembed test 2>&1)" != "test: Not TTF/OTF" ] ; then
  echo "TEST FAIL: not a font input test" 1>&2
  rm -f test
  exit 1
fi
rm -f test

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1*

%changelog
* Tue Jan 13 2026 NiceOS Team <niceos@ncsgp.ru> - 1.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
