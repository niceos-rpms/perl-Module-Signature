# RU: Ключи храним во временном каталоге.
# EN: Store keys in a temporary directory.
%global gnupghome %(mktemp --directory)

Name:           perl-Module-Signature
Version:        0.93
Release:        1%{?dist}
Summary:        CPAN signature management utilities
Summary(ru):    Утилиты управления CPAN-подписями

License:        CC0-1.0
URL:            https://metacpan.org/release/Module-Signature
Source0:        https://cpan.metacpan.org/modules/by-module/Module/Module-Signature-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  gnupg2
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76

# RU: Тесты (сеть запрещена, signature test выключаем).
# EN: Tests (no network, signature test disabled).
BuildRequires:  perl(IPC::Run)
BuildRequires:  perl(Test::More)

Requires:       gnupg2
Requires:       perl(Digest::SHA)
Requires:       perl(File::Temp)
Requires:       perl(IO::Socket::INET)
Requires:       perl(Text::Diff)
Requires:       perl(version)

%description
This package contains a command line tool and module for checking and creating
SIGNATURE files for Perl CPAN distributions.

%description -l ru
Пакет содержит модуль и утилиту командной строки для проверки и создания файлов
SIGNATURE для дистрибутивов Perl (CPAN).

%prep
%autosetup -n Module-Signature-%{version}

%build
export GNUPGHOME=%{gnupghome}
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
export GNUPGHOME=%{gnupghome}
# RU: signature test отключён: требует доступ к keyserver (сеть запрещена на билдере).
# EN: signature test disabled: requires access to a keyserver (network is disabled on builders).
%{__make} test TEST_SIGNATURE=0

%clean
rm -rf %{buildroot} %{gnupghome}

%files -f %{name}.files
%doc AUTHORS Changes SECURITY.md *.pub
%{_bindir}/cpansign

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 0.93-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
