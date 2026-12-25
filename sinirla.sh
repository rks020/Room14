#!/bin/sh
# sinirla.sh <saniye> komut... : yalnizca kendi baslattigi sureci sure dolunca kapatir
exec perl -e '$s=shift;$p=fork;if(!$p){exec @ARGV;exit 127}$SIG{ALRM}=sub{kill 9,$p;waitpid $p,0;print STDERR "SURE DOLDU\n";exit 124};alarm $s;waitpid $p,0;exit($?&127?128+($?&127):$?>>8)' "$@"
