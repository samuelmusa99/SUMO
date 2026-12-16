$ErrorActionPreference='Stop'
Push-Location $PSScriptRoot
try {
 foreach($case in 'sin_avenida','con_avenida'){
  $with=$case -eq 'con_avenida'
  $original=if($with){'../carriles_corregidos/ciclo_84/verde_24/costanera.net.xml'}else{'../sin_avenida/red.net.xml'}
  New-Item -ItemType Directory -Force $case | Out-Null
  $edges='<edge id="colinas_origen_actual" from="colinas_destino" to="1835291509" numLanes="2" speed="11.11" length="2200"/>'
  $links='<connection from="colinas_origen_actual" to="fuerzas_armadas_salida" fromLane="0" toLane="0"/><connection from="colinas_origen_actual" to="fuerzas_armadas_salida" fromLane="1" toLane="1"/>'
  if($with){
   $edges+='<edge id="colinas_origen_proyectada" from="colinas_destino" to="av_proyeccion_extremo" numLanes="2" speed="13.89" length="650"/>'
   $links+='<connection from="colinas_origen_proyectada" to="av_proyeccion_salida" fromLane="0" toLane="0"/><connection from="colinas_origen_proyectada" to="av_proyeccion_salida" fromLane="1" toLane="1"/>'
  }
  "<edges>$edges</edges>" | Set-Content "$case/colinas.edg.xml"
  "<connections>$links</connections>" | Set-Content "$case/colinas.con.xml"
  & netconvert -s $original -e "$case/colinas.edg.xml" -x "$case/colinas.con.xml" -o "$case/red.net.xml" --offset.disable-normalization true --geometry.avoid-overlap false --no-turnarounds true --junctions.corner-detail 5 --junctions.limit-turn-speed 5.5 --internal-junctions.vehicle-width 3 --rectangular-lane-cut false *> "$case/netconvert.log"
  if($LASTEXITCODE){throw (Get-Content -Raw "$case/netconvert.log")}
  [xml]$old=Get-Content -Raw $original
  [xml]$net=Get-Content -Raw "$case/red.net.xml"
  foreach($tag in 'edge','junction','connection'){
   # Keep all untouched junctions and links from the original network.
   $affected=@('1835291509','av_proyeccion_extremo','colinas_destino')
   $patchEdges=@('fuerzas_armadas_salida','colinas_actual','colinas_proyectada','colinas_origen_actual','colinas_origen_proyectada','av_proyeccion_salida','av_proyeccion_entrada')
   $affectedIncoming=@($net.SelectNodes('/net/edge') | Where-Object { $_.GetAttribute('to') -in $affected } | ForEach-Object id)
   $filter={
    param($x)
    if($tag -eq 'connection'){ $key=$x.GetAttribute('from'); if($key -in $affectedIncoming){return $true} }
    else { $key=$x.GetAttribute('id'); if($tag -eq 'junction' -and $key -in $affected){return $true}; if($tag -eq 'edge' -and $key -in $patchEdges){return $true} }
    foreach($j in $affected){ if($key.StartsWith(":${j}_")){return $true} }
    return $false
   }
   $previous=@($old.DocumentElement.SelectNodes($tag) | Where-Object { & $filter $_ })
   $replacement=@($net.DocumentElement.SelectNodes($tag) | Where-Object { & $filter $_ })
   $anchor=$previous[0]
   foreach($x in $replacement){[void]$old.DocumentElement.InsertBefore($old.ImportNode($x,$true),$anchor)}
   foreach($x in $previous){[void]$old.DocumentElement.RemoveChild($x)}
  }
  if($with){
   $turns=@($old.SelectNodes("//connection[@from='av_proyeccion_salida'][@tl]"))
   $program=$old.SelectSingleNode("//tlLogic[@id='$($turns[0].tl)']")
   $ph=@($program.SelectNodes('phase'))
   if($ph.Count -ne 9){throw 'Se esperaba un plan original de tres fases.'}
   $ph[0].SetAttribute('duration','24')
   $ph[3].SetAttribute('duration','16')
   $ph[6].SetAttribute('duration','18')
   foreach($color in 'G','y','r'){
    $state=('r' * $ph[0].state.Length).ToCharArray()
    foreach($turn in $turns){$state[[int]$turn.linkIndex]=[char]$color}
    $phase=$old.CreateElement('phase')
    $phase.SetAttribute('duration',@{G='10';y='3';r='1'}[$color])
    $phase.SetAttribute('state',(-join $state))
    [void]$program.AppendChild($phase)
   }
   if((($program.SelectNodes('phase') | ForEach-Object {[int]$_.duration}) | Measure-Object -Sum).Sum -ne 84){throw 'Ciclo incorrecto.'}
  }
  $old.Save((Join-Path $PWD "$case/red.net.xml"))
 }
}
finally {Pop-Location}
