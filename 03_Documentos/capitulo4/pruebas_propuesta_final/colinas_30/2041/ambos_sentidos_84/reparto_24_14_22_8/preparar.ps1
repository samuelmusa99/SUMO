$ErrorActionPreference='Stop'
Push-Location $PSScriptRoot
try {
 [xml]$net=Get-Content -Raw '../con_avenida/red.net.xml'
 $turn=$net.SelectSingleNode("//connection[@from='av_proyeccion_salida'][@tl]")
 $program=$net.SelectSingleNode("//tlLogic[@id='$($turn.tl)']")
 $phases=@($program.SelectNodes('phase'))
 if((($phases | ForEach-Object duration) -join ',') -ne '24,3,1,16,3,1,18,3,1,10,3,1'){throw 'Plan de referencia inesperado.'}
 $phases[3].SetAttribute('duration','14')
 $phases[6].SetAttribute('duration','22')
 $phases[9].SetAttribute('duration','8')
 $net.Save((Join-Path $PWD 'red.net.xml'))
}
finally {Pop-Location}
