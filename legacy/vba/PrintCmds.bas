Attribute VB_Name = "PrintCmds"
 Sub PrintWetDryPlanCNMP()
' PrintWetDryPlanCNMP Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideWetDryPlan")
    Application.Run ("UnHideCover")
    Sheets("Cover").Select
    Application.Run ("SetPrintConfig")
    ActiveSheet.PageSetup.PrintArea = "$A$1:$F$48"
    Range("A1:F48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("A1").Select
    Application.Run ("HideCover")
    Application.Run ("UnHideWetDryPlan")
    Sheets("WetDryPlan").Select
    Range("B1").Select
    Application.Run ("SetPrintConfig")
    ActiveSheet.PageSetup.PrintArea = "$B$1:$AJ$96"
    Range("B1:AJ96").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    ActiveSheet.PageSetup.PrintArea = "$AK$1:$AS$48"
    Range("AK1:AS48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("B1").Select
    myMessage = MsgBox("Do you want to Print the Tables?", vbYesNo)
    If myMessage = vbYes Then
        Application.Run ("HideWetDryPlan")
        Application.Run ("UnHideTables")
        Sheets("Tables").Select
        Application.Run ("PrintAllTables")
        Application.Run ("UnProtectMyWorkbook")
        Application.Run ("HideTables")
        Application.Run ("UnHideWetDryPlan")
        Sheets("WetDryPlan").Select
        Range("B1").Select
    Else
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
 Sub PrintNP_BothPlanCNMP()
' PrintNP_BothPlanCNMP Macro
' Macro recorded 08/30/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideNP_BothPlan")
    Application.Run ("UnHideCover")
    Sheets("Cover").Select
    Application.Run ("SetPrintConfig")
    ActiveSheet.PageSetup.PrintArea = "$A$1:$F$48"
    Range("A1:F48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("A1").Select
    Application.Run ("HideCover")
    Application.Run ("UnHideNP_BothPlan")
    Sheets("NP_BothPlan").Select
    Range("B1").Select
    Application.Run ("SetPrintConfig")
    ActiveSheet.PageSetup.PrintArea = "$B$1:$AJ$96"
    Range("B1:AJ96").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("B1").Select
    myMessage = MsgBox("Do you want to Print the Tables?", vbYesNo)
    If myMessage = vbYes Then
        Application.Run ("HideNP_BothPlan")
        Application.Run ("UnHideTables")
        Sheets("Tables").Select
        Application.Run ("PrintAllTables")
        Application.Run ("UnProtectMyWorkbook")
        Application.Run ("HideTables")
        Application.Run ("UnHideNP_BothPlan")
        Sheets("NP_BothPlan").Select
        Range("B1").Select
    Else
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
 Sub PrintEggPlanCNMP()
' PrintEggPlanCNMP Macro
' Macro recorded 08/29/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideEggPlan")
    Application.Run ("UnHideCover")
    Sheets("Cover").Select
    ActiveSheet.PageSetup.PrintArea = "$a$1:$f$48"
    Range("a1:f48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    ActiveSheet.PageSetup.PrintArea = "$a$1:$b$48"
    Range("a1").Select
    Application.Run ("HideCover")
    Application.Run ("UnHideEggPlan")
    Sheets("EggPlan").Select
    Range("B1").Select
    Application.Run ("SetPrintConfig")
    ActiveSheet.PageSetup.PrintArea = "$B$1:$AJ$96"
    Range("B1:AJ96").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    ActiveSheet.PageSetup.PrintArea = "$AK$1:$AS$48"
    Range("AK1:AS48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("B1").Select
    myMessage = MsgBox("Do you want to Print the Tables?", vbYesNo)
    If myMessage = vbYes Then
        Application.Run ("HideEggPlan")
        Application.Run ("UnHideTables")
        Sheets("Tables").Select
        Application.Run ("PrintAllTables")
        Application.Run ("UnProtectMyWorkbook")
        Application.Run ("HideTables")
        Application.Run ("UnHideEggPlan")
        Sheets("EggPlan").Select
        Range("B1").Select
    Else
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
 Sub PrintNP_SolidsPlanCNMP()
' PrintNP_SolidsPlanCNMP Macro
' Macro recorded 08/29/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideNP_SolidsPlan")
    Application.Run ("UnHideCover")
    Sheets("Cover").Select
    Application.Run ("SetPrintConfig")
    ActiveSheet.PageSetup.PrintArea = "$A$1:$F$48"
    Range("A1:F48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("A1").Select
    Application.Run ("HideCover")
    Application.Run ("UnHideNP_SolidsPlan")
    Sheets("NP_SolidsPlan").Select
    Range("B1").Select
    Application.Run ("SetPrintConfig")
    ActiveSheet.PageSetup.PrintArea = "$B$1:$AA$96"
    Range("B1:AA96").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("B1").Select
    myMessage = MsgBox("Do you want to Print the Tables?", vbYesNo)
    If myMessage = vbYes Then
        Application.Run ("HideNP_SolidsPlan")
        Application.Run ("UnHideTables")
        Sheets("Tables").Select
        Application.Run ("PrintAllTables")
        Application.Run ("UnProtectMyWorkbook")
        Application.Run ("HideTables")
        Application.Run ("UnHideNP_SolidsPlan")
        Sheets("NP_SolidsPlan").Select
        Range("B1").Select
    Else
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
 Sub PrintWetPlanCNMP()
' PrintWetPlanCNMP Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideWetPlan")
    Application.Run ("UnHideCover")
    Sheets("Cover").Select
    ActiveSheet.PageSetup.PrintArea = "$A$1:$F$48"
    Range("A1:F48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    ActiveSheet.PageSetup.PrintArea = "$A$1:$B$48"
    Range("A1").Select
    Application.Run ("HideCover")
    Application.Run ("UnHideWetPlan")
    Sheets("WetPlan").Select
    Range("B1").Select
    Application.Run ("SetPrintConfig")
    ActiveSheet.PageSetup.PrintArea = "$B$1:$AJ$96"
    Range("B1:AJ96").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("B1").Select
    myMessage = MsgBox("Do you want to Print the Tables?", vbYesNo)
    If myMessage = vbYes Then
        Application.Run ("HideWetPlan")
        Application.Run ("UnHideTables")
        Sheets("Tables").Select
        Application.Run ("PrintWetTables")
        Application.Run ("UnProtectMyWorkbook")
        Application.Run ("HideTables")
        Application.Run ("UnHideWetPlan")
        Sheets("WetPlan").Select
        Range("B1").Select
    Else
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
 Sub PrintNP_EffPlan()
' PrintNP_EffWetPlan Macro
' Macro recorded 08/30/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideNP_EffPlan")
    Application.Run ("UnHideCover")
    Sheets("Cover").Select
    ActiveSheet.PageSetup.PrintArea = "$A$1:$F$48"
    Range("A1:F48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("A1").Select
    Application.Run ("HideCover")
    Application.Run ("UnHideNP_EffPlan")
    Sheets("NP_EffPlan").Select
    Range("B1").Select
    Application.Run ("SetPrintConfig")
    ActiveSheet.PageSetup.PrintArea = "$B$1:$AA$96"
    Range("B1:AA96").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("B1").Select
    myMessage = MsgBox("Do you want to Print the Tables?", vbYesNo)
    If myMessage = vbYes Then
        Application.Run ("HideNP_EffPlan")
        Application.Run ("UnHideTables")
        Sheets("Tables").Select
        Application.Run ("PrintWetTables")
        Application.Run ("UnProtectMyWorkbook")
        Application.Run ("HideTables")
        Application.Run ("UnHideNP_EffPlan")
        Sheets("NP_EffPlan").Select
        Range("B1").Select
    Else
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
 Sub PrintDryPlanCNMP()
' PrintDryPlanCNMP Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideDryPlan")
    Application.Run ("UnHideCover")
    Sheets("Cover").Select
    ActiveSheet.PageSetup.PrintArea = "$A$1:$F$48"
    Range("A1:F48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("A1").Select
    Application.Run ("HideCover")
    Application.Run ("UnHideDryPlan")
    Sheets("DryPlan").Select
    Range("B1").Select
    Application.Run ("SetPrintConfig")
    ActiveSheet.PageSetup.PrintArea = "$B$1:$AJ$96"
    Range("B1:AJ96").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("B1").Select
    myMessage = MsgBox("Do you want to Print the Tables?", vbYesNo)
    If myMessage = vbYes Then
        Application.Run ("HideDryPlan")
        Application.Run ("UnHideTables")
        Sheets("Tables").Select
        Application.Run ("PrintDryTables")
        Application.Run ("UnProtectMyWorkbook")
        Application.Run ("HideTables")
        Application.Run ("UnHideDryPlan")
        Sheets("DryPlan").Select
        Range("B1").Select
    Else
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
 Sub PrintBiosolidPlanCNMP()
' PrintBiosolidPlanCNMP Macro
' Macro recorded 08/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideBiosolidPlan")
    Application.Run ("UnHideCover")
    Sheets("Cover").Select
    ActiveSheet.PageSetup.PrintArea = "$A$1:$F$48"
    Range("A1:F48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("A1").Select
    Application.Run ("HideCover")
    Application.Run ("UnHideBiosolidPlan")
    Sheets("BiosolidPlan").Select
    Range("B1").Select
    Application.Run ("SetPrintConfig")
    ActiveSheet.PageSetup.PrintArea = "$B$1:$O$96"
    Range("B1:O96").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    ActiveSheet.PageSetup.PrintArea = "$P$1:$V$48"
    Range("P1:V48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("B1").Select
    myMessage = MsgBox("Do you want to Print the Tables?", vbYesNo)
    If myMessage = vbYes Then
        Application.Run ("PrintBiosolidTables")
        Application.Run ("UnProtectMyWorkbook")
        Application.Run ("HideTables")
        Application.Run ("UnHideBiosolidPlan")
        Sheets("BiosolidPlan").Select
        Range("B1").Select
    Else
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
 Sub PrintNP_CkPlanCNMP()
' PrintNP_CkPlanCNMP Macro
' Macro recorded 08/31/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideNP_CkPlan")
    Application.Run ("UnHideCover")
    Sheets("Cover").Select
    ActiveSheet.PageSetup.PrintArea = "$a$1:$f$48"
    Range("a1:f48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("a1").Select
    Application.Run ("HideCover")
    Application.Run ("UnHideNP_CkPlan")
    Sheets("NP_CkPlan").Select
    Range("B1").Select
    Application.Run ("SetPrintConfig")
    ActiveSheet.PageSetup.PrintArea = "$B$1:$AC$96"
    Range("B1:AC96").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("B1").Select
    myMessage = MsgBox("Do you want to Print the Tables for the Chicken Plan?", vbYesNo)
    If myMessage = vbYes Then
        Application.Run ("HideNP_CkPlan")
        Application.Run ("UnHideChickenPlan")
        Sheets("ChickenPlan").Select
        Application.Run ("PrintChickenTables")
        Range("B1").Select
        Application.Run ("UnProtectMyWorkbook")
        Application.Run ("HideChickenPlan")
        Application.Run ("UnHideNP_CkPlan")
        Sheets("NP_CkPlan").Select
        Range("B1").Select
    Else
    End If
    Range("B1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
 Sub PrintChickenCNMP()
' PrintChickenCNMP Macro
' Macro recorded 08/30/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideChickenPlan")
    Application.Run ("UnHideLitterInfo")
    Sheets("LitterInfo").Select
    Range("B13").Select
        If (ActiveCell = "Yes") Then
            Application.Run ("HideLitterInfo")
            Application.Run ("UnHideCover")
            Sheets("Cover").Select
            ActiveSheet.PageSetup.PrintArea = "$b$1:$g$48"
            Range("b1:i48").Select
            ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
            Range("b1").Select
            Application.Run ("HideCover")
            Application.Run ("UnHideChickenPlan")
            Sheets("ChickenPlan").Select
            Application.Run ("SetPrintConfig")
            ActiveSheet.PageSetup.PrintArea = "$B$1:$AM$96"
            Range("B1:AM96").Select
            ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
            Range("B1").Select
            myMessage = MsgBox("Do you want to Print the Tables for the Chicken Plan?", vbYesNo)
            If myMessage = vbYes Then
                Application.Run ("PrintChickenTables")
                Range("B1").Select
            Else
            End If
        Else
            If (ActiveCell = "No") Then
                Application.Run ("HideLitterInfo")
                Application.Run ("PrintNP_CkPlanCNMP")
            End If
        End If
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintWetTables()
' PrintWetTables Macro
' Macro recorded 06/17/05 by jim.childers
        Application.Run ("UnProtectMyWorkbook")
        myMessage = MsgBox("Do you want to Print All of the Tables for Effluent?", vbYesNo)
            If myMessage = vbYes Then
                Application.Run ("UnprotectMyWorkbook")
                Application.Run ("HideTables")
                Application.Run ("UnprotectHideTables")
                Sheets("Tables").Select
                Range("B1").Select
                Application.Run ("SetPrintConfig")
                Application.Run ("PrintTable1")
                Application.Run ("PrintTable2")
                Application.Run ("PrintTable3")
                Application.Run ("PrintTable8")
                Application.Run ("PrintTable9")
                Application.Run ("PrintTable10")
                Application.Run ("PrintTable11")
                Application.Run ("PrintTable12")
                Application.Run ("PrintTable13")
                Application.Run ("UnprotectMyWorkbook")
                Application.Run ("UnHideGeneral")
                Sheets("General").Select
                Range("B30").Select
                    If (ActiveCell = "Yes") Then
                        Application.Run ("HideGeneral")
                        Application.Run ("PrintAllEntrySheets")
                        Sheets("Tables").Select
                    Else
                        Application.Run ("HideGeneral")
                        Application.Run ("ProtectMyWorkbook")
                        Sheets("Tables").Select
                    End If
            Else
                Application.Run ("UnprotectMyWorkbook")
                Sheets("Tables").Select
                Application.Run ("SetPrintConfig")
                Application.Run ("PrintSpecificTable")
            End If
      Application.Run ("UnProtectMyWorkbook")
      Application.Run ("UnHideWetPlan")
      Application.Run ("HideTables")
      Sheets("WetPlan").Select
      Range("B1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintDryTables()
' PrintDryTables Macro
' Macro recorded 06/17/05 by jim.childers
        myMessage = MsgBox("Do you want to Print All of the Tables for Solids?", vbYesNo)
            If myMessage = vbYes Then
                Application.Run ("UnprotectMyWorkbook")
                Application.Run ("HideTables")
                Application.Run ("UnProtectHideTables")
                Sheets("Tables").Select
                Range("B1").Select
                Application.Run ("SetPrintConfig")
                Application.Run ("PrintTable1")
                Application.Run ("PrintTable2")
                Application.Run ("PrintTable3")
                Application.Run ("PrintTable4")
                Application.Run ("PrintTable5")
                Application.Run ("PrintTable6")
                Application.Run ("PrintTable7")
                Application.Run ("PrintTable13")
                Application.Run ("UnprotectMyWorkbook")
                Application.Run ("UnHideGeneral")
                Sheets("General").Select
                Range("B30").Select
                    If (ActiveCell = "Yes") Then
                        Application.Run ("HideGeneral")
                        Application.Run ("PrintAllEntrySheets")
                        Sheets("Tables").Select
                    Else
                        Application.Run ("HideGeneral")
                        Application.Run ("ProtectMyWorkbook")
                        Sheets("Tables").Select
                    End If
                Application.Run ("UnProtectMyWorkbook")
                Application.Run ("HideTables")
                Application.Run ("ProtectMyWorkbook")
            Else
                Application.Run ("UnprotectMyWorkbook")
                Sheets("Tables").Select
                Application.Run ("SetPrintConfig")
                Application.Run ("PrintSpecificTable")
                Application.Run ("UnProtectMyWorkbook")
                Application.Run ("HideTables")
                Application.Run ("ProtectMyWorkbook")
            End If
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideDryPlan")
    Sheets("DryPlan").Select
    Range("B1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintBiosolidTables()
' PrintBiosolidTables Macro
' Macro recorded 08/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
      Application.Run ("UnHideTables")
        myMessage = MsgBox("Do you want to Print All of the Tables for Biosolids?", vbYesNo)
            If myMessage = vbYes Then
                Application.Run ("UnprotectMyWorkbook")
                Application.Run ("HideTables")
                Application.Run ("UnProtectHideP_Report")
                Application.Run ("Print_PI_Report")
                Application.Run ("ProtectHidePI_Report")
                Application.Run ("UnProtectHideTables")
                Sheets("Tables").Select
                Range("B1").Select
                Application.Run ("SetPrintConfig")
                Application.Run ("PrintTable1")
                Application.Run ("PrintTable2")
                Application.Run ("PrintTable3")
                Application.Run ("PrintTable4")
                Application.Run ("PrintTable5")
                Application.Run ("PrintTable6")
                Application.Run ("PrintTable7")
                Application.Run ("PrintTable13")
                Application.Run ("UnprotectMyWorkbook")
                Application.Run ("UnHideGeneral")
                Sheets("General").Select
                Range("B30").Select
                    If (ActiveCell = "Yes") Then
                        Application.Run ("HideGeneral")
                        Application.Run ("PrintAllEntrySheets")
                        Sheets("Tables").Select
                    Else
                        Application.Run ("HideGeneral")
                        Application.Run ("ProtectMyWorkbook")
                        Sheets("Tables").Select
                    End If
                Application.Run ("UnProtectMyWorkbook")
                Application.Run ("HideTables")
                Application.Run ("ProtectMyWorkbook")
            Else
                Application.Run ("UnprotectMyWorkbook")
                Sheets("Tables").Select
                Application.Run ("SetPrintConfig")
                Application.Run ("PrintSpecificTable")
                Application.Run ("UnProtectMyWorkbook")
                Application.Run ("HideTables")
                Application.Run ("ProtectMyWorkbook")
            End If
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideBiosolidPlan")
    Sheets("BiosolidPlan").Select
    Range("B1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintNP_SolidsTables()
' PrintNP_SolidsTables Macro
' Macro recorded 08/29/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideNP_SolidsPlan")
    Application.Run ("UnHideTables")
    Sheets("Tables").Select
    Application.Run ("PrintDryTables")
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideTables")
    Application.Run ("UnHideNP_SolidsPlan")
    Sheets("NP_SolidsPlan").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintNP_EffTables()
' PrintNP_EffTables Macro
' Macro recorded 08/30/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideNP_EffPlan")
    Application.Run ("UnHideTables")
    Sheets("Tables").Select
    Application.Run ("PrintWetTables")
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideTables")
    Application.Run ("UnHideNP_EffPlan")
    Sheets("NP_EffPlan").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintNP_BothTables()
' PrintNP_BothTables Macro
' Macro recorded 08/30/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideNP_BothPlan")
    Application.Run ("UnHideTables")
    Sheets("Tables").Select
    Application.Run ("PrintAllTables")
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideTables")
    Application.Run ("UnHideNP_BothPlan")
    Sheets("NP_BothPlan").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintEggTables()
' PrintEggTables Macro
' Macro recorded 08/29/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideEggPlan")
    Application.Run ("UnHideTables")
    Sheets("Tables").Select
    Application.Run ("PrintAllTables")
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideTables")
    Application.Run ("UnHideEggPlan")
    Sheets("EggPlan").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintAllTables()
' PrintAllTables Macro
' Macro recorded 06/17/05 by jim.childers
    myMessage = MsgBox("Do you want to Print All Tables for both Effluent and Solids?", vbYesNo)
        If myMessage = vbYes Then

            Application.Run ("UnProtectHideTables")
            Sheets("Tables").Select
            Range("B1").Select
            Application.Run ("SetPrintConfig")
            Application.Run ("PrintTable1")
            Application.Run ("PrintTable2")
            Application.Run ("PrintTable3")
            Application.Run ("PrintTable4")
            Application.Run ("PrintTable5")
            Application.Run ("PrintTable6")
            Application.Run ("PrintTable7")
            Application.Run ("PrintTable8")
            Application.Run ("PrintTable9")
            Application.Run ("PrintTable10")
            Application.Run ("PrintTable11")
            Application.Run ("PrintTable12")
            Application.Run ("PrintTable13")
            Application.Run ("UnprotectMyWorkbook")
            Application.Run ("UnHideGeneral")
            Sheets("General").Select
            Range("B30").Select
                If (ActiveCell = "Yes") Then
                    Application.Run ("HideGeneral")
                    Application.Run ("PrintAllEntrySheets")
                Else
                    Application.Run ("HideGeneral")
                    Application.Run ("ProtectMyWorkbook")
                End If
        Else
        myMessage = MsgBox("Do you want to Print All of the Tables for Solids/Biosolids?", vbYesNo)
            If myMessage = vbYes Then
                Application.Run ("UnprotectMyWorkbook")
                Application.Run ("UnProtectHideTables")
                Sheets("Tables").Select
                Range("B1").Select
                Application.Run ("SetPrintConfig")
                Application.Run ("PrintTable1")
                Application.Run ("PrintTable2")
                Application.Run ("PrintTable3")
                Application.Run ("PrintTable4")
                Application.Run ("PrintTable5")
                Application.Run ("PrintTable6")
                Application.Run ("PrintTable7")
                Application.Run ("PrintTable13")
                Application.Run ("UnprotectMyWorkbook")
                Application.Run ("UnHideGeneral")
                Sheets("General").Select
                Range("B30").Select
                    If (ActiveCell = "Yes") Then
                        Application.Run ("HideGeneral")
                        Application.Run ("PrintAllEntrySheets")
                    Else
                        Application.Run ("HideGeneral")
                        Application.Run ("ProtectMyWorkbook")
                    End If
            Else
            myMessage = MsgBox("Do you want to Print All of the Tables for Effluent?", vbYesNo)
                If myMessage = vbYes Then
                    Application.Run ("UnprotectMyWorkbook")
                    Application.Run ("HideTables")
                    Application.Run ("UnProtectHideTables")
                    Sheets("Tables").Select
                    Range("B1").Select
                    Application.Run ("SetPrintConfig")
                    Application.Run ("PrintTable1")
                    Application.Run ("PrintTable2")
                    Application.Run ("PrintTable3")
                    Application.Run ("PrintTable8")
                    Application.Run ("PrintTable9")
                    Application.Run ("PrintTable10")
                    Application.Run ("PrintTable11")
                    Application.Run ("PrintTable12")
                    Application.Run ("PrintTable13")
                    Application.Run ("UnprotectMyWorkbook")
                    Application.Run ("UnHideGeneral")
                    Sheets("General").Select
                    Range("B30").Select
                        If (ActiveCell = "Yes") Then
                            Application.Run ("HideGeneral")
                            Application.Run ("PrintAllEntrySheets")
                        Else
                            Application.Run ("HideGeneral")
                            Application.Run ("ProtectMyWorkbook")
                        End If
                Else
                Application.Run ("UnprotectMyWorkbook")
                Sheets("Tables").Select
                Application.Run ("SetPrintConfig")
                Application.Run ("PrintSpecificTable")
                Application.Run ("ProtectMyWorkbook")
                End If
            End If
        End If
    Application.Run ("ProtectTables")
End Sub
Sub PrintNP_CkTables()
' PrintNP_CkTables Macro
' Macro recorded 08/30/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    myMessage = MsgBox("Do you want to Print All of the Chicken Tables?", vbYesNo)
        If myMessage = vbYes Then
            Application.Run ("ProtectHideNP_CkPlan")
            Application.Run ("UnProtectHideP_Report")
            Application.Run ("Print_PI_Report")
            Application.Run ("ProtectHidePI_Report")
            Application.Run ("UnProtectHideChickenPlan")
            Sheets("ChickenPlan").Select
            Application.Run ("SetPrintConfig")
            Application.Run ("PrintChickenTable1")
            Application.Run ("PrintChickenTable2")
            Application.Run ("PrintChickenTable3")
            Application.Run ("PrintChickenTable4")
            Application.Run ("PrintChickenTable5")
            Application.Run ("PrintChickenTable6")
            Application.Run ("PrintChickenTable7")
            Range("B1").Select
            Application.Run ("UnProtectMyWorkbook")
            Application.Run ("HideChickenPlan")
            Application.Run ("UnHideTables")
            Sheets("Tables").Select
            Application.Run ("PrintTable13")
            Application.Run ("UnprotectMyWorkbook")
            Application.Run ("UnHideGeneral")
            Sheets("General").Select
            Range("B30").Select
                If (ActiveCell = "Yes") Then
                    Application.Run ("HideGeneral")
                    Application.Run ("PrintAllEntrySheets")
                    Sheets("Tables").Select
                Else
                    Application.Run ("HideGeneral")
                    Application.Run ("ProtectMyWorkbook")
                    Sheets("Tables").Select
                End If
            Application.Run ("UnprotectMyWorkbook")
            Application.Run ("HideTables")
            Application.Run ("UnHideNP_CkPlan")
            Sheets("NP_CkPlan").Select
            Range("B1").Select
        Else
        End If
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintChickenTables()
' PrintChickenTables Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    myMessage = MsgBox("Do you want to Print All of the Chicken Tables?", vbYesNo)
        If myMessage = vbYes Then
            Application.Run ("ProtectHideChickenPlan")
            Application.Run ("UnProtectHideP_Report")
            Application.Run ("Print_PI_Report")
            Application.Run ("ProtectHidePI_Report")
            Application.Run ("UnProtectHideChickenPlan")
            Sheets("ChickenPlan").Select
            Application.Run ("SetPrintConfig")
            Application.Run ("PrintChickenTable1")
            Application.Run ("PrintChickenTable2")
            Application.Run ("PrintChickenTable3")
            Application.Run ("PrintChickenTable4")
            Application.Run ("PrintChickenTable5")
            Application.Run ("PrintChickenTable6")
            Application.Run ("PrintChickenTable7")
            Range("B1").Select
            Application.Run ("UnprotectMyWorkbook")
            Application.Run ("HideChickenPlan")
            Application.Run ("UnHideTables")
            Sheets("Tables").Select
            Application.Run ("PrintTable13")
            Application.Run ("UnProtectMyWorkbook")
            Application.Run ("UnHideGeneral")
            Sheets("General").Select
            Range("B30").Select
                If (ActiveCell = "Yes") Then
                    Application.Run ("HideGeneral")
                    Application.Run ("PrintAllEntrySheets")
'                    Application.Run ("UnProtectMyWorkbook")
                    Sheets("Tables").Select
                Else
                    Application.Run ("HideGeneral")
                    Application.Run ("ProtectMyWorkbook")
                    Sheets("Tables").Select
                End If
            Application.Run ("UnProtectMyWorkbook")
            Application.Run ("UnHideChickenPlan")
            Application.Run ("ProtectHideTables")
            Sheets("ChickenPlan").Select
            Range("B1").Select
        Else
        End If
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintChickenTable8only()
' PrintChickenTable8only Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideChickenPlan")
    Application.Run ("UnHideTables")
    Sheets("Tables").Select
    Application.Goto Reference:="R90C120"
    Application.Goto Reference:="R48C99"
    Application.Run ("PrintTable13")
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideTables")
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideChickenPlan")
    Sheets("ChickenPlan").Select
    Range("B1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintSpecificTable()
' PrintSpecificTable Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Dim myCells
    On Error Resume Next
    Set myCells = Application.InputBox(prompt:="Type the Range of Cells or Highlight the Table to Print - _                                        e.g. A3:AJ __ (row for the last row desired)", Type:=8)
    myCells.Select
    Err.Clear
    ActiveSheet.PageSetup.PrintArea = "myCells"
    Selection.PrintOut Copies:=1, Collate:=True
    Range("B1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub SetPrintConfig()
' SetPrintConfig Macro
' Macro recorded 06/17/05 by jim.childers
       With ActiveSheet.PageSetup
           .CenterHeader = "&""Arial,Bold""&14Waste Utilization and Nutrient Management Plan"
           .LeftMargin = Application.InchesToPoints(0.6)
           .RightMargin = Application.InchesToPoints(0.25)
           .TopMargin = Application.InchesToPoints(0.5)
           .BottomMargin = Application.InchesToPoints(0#)
           .HeaderMargin = Application.InchesToPoints(0.25)
           .FooterMargin = Application.InchesToPoints(0#)
           .CenterHorizontally = True
           .Orientation = xlPortrait
           .PaperSize = xlPaperLetter
           .PrintGridlines = False
           .Zoom = 99
       End With
End Sub
Sub SetPrintEntryConfig()
' SetPrintEntryConfig Macro
' Macro recorded 10/06/05 by jim.childers
       With ActiveSheet.PageSetup
           .CenterHeader = "&""Arial,Bold""&14Waste Utilization and Nutrient Management Data Entries"
           .LeftMargin = Application.InchesToPoints(0.75)
           .RightMargin = Application.InchesToPoints(0.25)
           .TopMargin = Application.InchesToPoints(0.75)
           .BottomMargin = Application.InchesToPoints(0#)
           .HeaderMargin = Application.InchesToPoints(0.25)
           .FooterMargin = Application.InchesToPoints(0#)
           .CenterHorizontally = True
           .Orientation = xlPortrait
           .PaperSize = xlPaperLetter
           .PrintGridlines = False
           .Zoom = 99
       End With
End Sub
Sub PrintChickenTable1()
' PrintChickenTable1 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$AN$1:$AW$48"
    Range("AN1:AW48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("AN1").Select
    Application.Run ("protectchickenplan")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintChickenTable2()
' PrintChickenTable2 Macro
' Macro recorded 07/01/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$AN$49:$AW$96"
    Range("AN49:AW96").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("AN1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintTable1()
' PrintTable1 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$B$1:$K$48"
    Range("B1:K48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("B1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintTable2()
' PrintTable2 Macro
' Macro recorded 07/01/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$B$49:$K$96"
    Range("B49:K96").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("B1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintChickenTable3()
' PrintChickenTable3 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$AX$1:$BF$48"
    Range("AX1:BF48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("AX53").Select
    If (ActiveCell = "") Then
        Exit Sub
    Else
        ActiveSheet.PageSetup.PrintArea = "$AX$49:$BF$96"
        Range("AX49:BF96").Select
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    End If
    Range("AX1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintTable3()
' PrintTable3 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$L$1:$u$48"
    Range("L1:u48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("L53").Select
    If (ActiveCell = "") Then
        Exit Sub
    Else
        ActiveSheet.PageSetup.PrintArea = "$L$49:$u$96"
        Range("L49:u96").Select
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    End If
    Range("L1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintChickenTable4()
' PrintChickenTable4 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$BG$1:$BQ$48"
    Range("BG1:BQ48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("BH55").Select
    If (ActiveCell = "") Then
        Exit Sub
    Else
        ActiveSheet.PageSetup.PrintArea = "$BG$49:$BQ$96"
        Range("BG49:BQ96").Select
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    End If
    Range("BG1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintTable4()
' PrintTable4 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$v$1:$Af$48"
    Range("v1:af48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("V55").Select
    If (ActiveCell = "") Then
        Exit Sub
    Else
        ActiveSheet.PageSetup.PrintArea = "$v$49:$Af$96"
        Range("v49:Af96").Select
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    End If
    Range("v1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintChickenTable5()
' PrintChickentTable5 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$BR$1:$BZ$48"
    Range("BR1:BZ48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("BR53").Select
    If (ActiveCell = "") Then
        Exit Sub
    Else
        ActiveSheet.PageSetup.PrintArea = "$BR$49:$BZ$96"
        Range("BR49:BZ96").Select
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    End If
    Range("BR1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintTable5()
' PrintTable5 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$Ag$1:$Ao$48"
    Range("Ag1:Ao48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("Ag53").Select
    If (ActiveCell = "") Then
        Exit Sub
    Else
        ActiveSheet.PageSetup.PrintArea = "$Ag$49:$Ao$96"
        Range("Ag49:Ao96").Select
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    End If
    Range("Ag1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintChickenTable6()
' PrintChickenTable6 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$CA$1:$CM$48"
    Range("CA1:CM48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("CA53").Select
    If (ActiveCell = "") Then
        Exit Sub
    Else
        ActiveSheet.PageSetup.PrintArea = "$CA$49:$CM$96"
        Range("CA49:CM96").Select
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    End If
    Range("CA1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintTable6()
' PrintTable6 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$Ap$1:$ba$48"
    Range("Ap1:ba48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("Ap53").Select
    If (ActiveCell = "") Then
        Exit Sub
    Else
        ActiveSheet.PageSetup.PrintArea = "$Ap$49:$ba$96"
        Range("Ap49:ba96").Select
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    End If
    Range("An1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintChickenTable7()
' PrintChickenTable7 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$CN$1:$CV$48"
    Range("CN1:CV48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("CN53").Select
    If (ActiveCell = "") Then
        Exit Sub
    Else
        ActiveSheet.PageSetup.PrintArea = "$CN$49:$CV$96"
        Range("CN49:CV96").Select
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    End If
    Range("CN1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintTable7()
' PrintTable7 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$bb$1:$Bj$48"
    Range("bb1:Bj48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("bb53").Select
    If (ActiveCell = "") Then
        Exit Sub
    Else
        ActiveSheet.PageSetup.PrintArea = "$bb$49:$Bj$96"
        Range("bb49:Bj96").Select
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    End If
    Range("bb1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintTable8()
' PrintTable8 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$Bk$1:$Bu$48"
    Range("Bk1:Bu48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("Bl55").Select
    If (ActiveCell = "") Then
        Exit Sub
    Else
        ActiveSheet.PageSetup.PrintArea = "$Bk$49:$Bu$96"
        Range("Bk49:Bu96").Select
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    End If
    Range("Bk1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintTable9()
' PrintTable9 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$Bv$1:$cd$48"
    Range("Bv1:cd48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("Bv53").Select
    If (ActiveCell = "") Then
        Exit Sub
    Else
        ActiveSheet.PageSetup.PrintArea = "$Bv$49:$cd$96"
        Range("Bv49:cd96").Select
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    End If
    Range("Bv1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintTable10()
' PrintTable10 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$ce$1:$Cr$48"
    Range("ce1:Cr48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("ce53").Select
    If (ActiveCell = "") Then
        Exit Sub
    Else
        ActiveSheet.PageSetup.PrintArea = "$ce$49:$Cr$96"
        Range("ce49:Cr96").Select
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    End If
    Range("ce1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintTable11()
' PrintTable11 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$Cs$1:$da$48"
    Range("Cs1:da48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("Cs53").Select
    If (ActiveCell = "") Then
        Exit Sub
    Else
        ActiveSheet.PageSetup.PrintArea = "$Cs$49:$da$96"
        Range("Cs49:da96").Select
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    End If
    Range("Cs1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintTable12()
' PrintTable12 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$db$1:$dn$48"
    Range("db1:Dn48").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("db1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintTable13()
' PrintTable13 Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    ActiveSheet.PageSetup.PrintArea = "$db$49:$Dn$96"
    Range("db49:Dn96").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("B1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintTableActualAppl()
' PrintTableActualAppl Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    With ActiveSheet.PageSetup
           .PrintTitleRows = "$3:$8"
           .CenterHeader = "&""Arial,Bold""&14Waste Utilization and Nutrient Management Plan Documentation"
           .LeftMargin = Application.InchesToPoints(0.5)
           .RightMargin = Application.InchesToPoints(0.5)
           .TopMargin = Application.InchesToPoints(0.75)
           .HeaderMargin = Application.InchesToPoints(0.5)
           .CenterHorizontally = True
           .CenterVertically = True
           .Orientation = xlLandscape
           .PaperSize = xlPaperLetter
           .PrintGridlines = False
           .Zoom = 95
    End With
    ActiveSheet.PageSetup.PrintArea = "$A$9:$N$35"
    Range("A9:N35").Select
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Range("A36").Select
    If (ActiveCell = "") Then
        Range("A2").Select
        Exit Sub
    Else
        ActiveSheet.PageSetup.PrintArea = "$A$36:$N$62"
        Range("A36:N62").Select
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
        Range("A63").Select
        If (ActiveCell = "") Then
            Range("A2").Select
            Exit Sub
        Else
            Range("A63:N89").Select
            ActiveSheet.PageSetup.PrintArea = "$A$63:$N$89"
            ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
        End If
    End If
    Range("A2").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Print_AWC()
' Print_AWC Macro
' Macro recorded 08/11/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideCIS")
    Sheets("CIS").Select
    Range("t5").Select
    If (ActiveCell = 0) Then
        Application.Goto Reference:="R2C13"
        Application.Run ("HideCIS")
        Application.Run ("ProtectMyWorkbook")
        Exit Sub
    Else
        Application.Run ("UnProtectMyWorkbook")
        Application.Run ("UnHideAWC")
        Sheets("AWC").Select
        Range("A7").Select
        With ActiveSheet.PageSetup
            .PrintTitleRows = "$2:$6"
            .CenterHeader = "&""Arial,Bold""&14Available Water Capacity Entries"
            .LeftMargin = Application.InchesToPoints(0.5)
            .RightMargin = Application.InchesToPoints(0.5)
            .TopMargin = Application.InchesToPoints(0.75)
            .CenterHorizontally = True
            .Orientation = xlLandscape
            .Zoom = 99
        End With
        Range("A7:AA33").Select
        ActiveSheet.PageSetup.PrintArea = "$A$7:$AA$33"
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
        Application.Goto Reference:="R7C1"
        Range("Ab34").Select
        If (ActiveCell = "") Then
            Application.Goto Reference:="R7C1"
            Application.Goto Reference:="R2C1"
            Application.Run ("HideAWC")
            Application.Run ("ProtectMyWorkbook")
            Exit Sub
        Else
            Range("A34:AA60").Select
            ActiveSheet.PageSetup.PrintArea = "$A$34:$AA$60"
            ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
            Application.Goto Reference:="R7C1"
            Range("Ab61").Select
            If (ActiveCell = "") Then
                Application.Goto Reference:="R7C1"
                Application.Goto Reference:="R2C1"
                Application.Run ("HideAWC")
                Application.Run ("ProtectMyWorkbook")
                Exit Sub
            Else
                Range("A61:AA86").Select
                ActiveSheet.PageSetup.PrintArea = "$A$61:$AA$86"
                ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
                Application.Goto Reference:="R2C1"
            End If
            Application.Goto Reference:="R7C1"
            Application.Goto Reference:="R2C1"
        End If
    End If
    Application.Run ("HideAWC")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Print_CIS()
' Print_CIS Macro
' Macro recorded 08/11/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideCIS")
    Sheets("CIS").Select
    Range("A2").Select
    With ActiveSheet.PageSetup
        .PrintTitleRows = "$3:$5"
        .CenterHeader = "&""Arial,Bold""&14Soil Test, Crop Information and Plant Analysis Data Entries"
        .LeftMargin = Application.InchesToPoints(0.5)
        .RightMargin = Application.InchesToPoints(0.5)
        .TopMargin = Application.InchesToPoints(0.75)
        .FooterMargin = Application.InchesToPoints(0.5)
        .CenterVertically = True
        .Orientation = xlLandscape
        .Zoom = 90
    End With
    Range("C6:Q32").Select
    ActiveSheet.PageSetup.PrintArea = "$C$6:$r$32"
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Application.Goto Reference:="R6C3"
    Range("H33").Select
    If (ActiveCell = "") Then
        Application.Goto Reference:="R6C3"
        Application.Goto Reference:="R2C3"
        Application.Run ("HideCIS")
        Application.Run ("ProtectMyWorkbook")
        Exit Sub
    Else
        Range("C33:Q59").Select
        ActiveSheet.PageSetup.PrintArea = "$C$33:$Q$59"
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
        Application.Goto Reference:="R7C1"
        Range("H60").Select
        If (ActiveCell = "") Then
            Application.Goto Reference:="R6C3"
            Application.Goto Reference:="R2C3"
            Application.Run ("HideCIS")
            Application.Run ("ProtectMyWorkbook")
            Exit Sub
        Else
            Range("C60:Q85").Select
            ActiveSheet.PageSetup.PrintArea = "$C$60:$Q$85"
            ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
            Application.Goto Reference:="R2C3"
            Application.Run ("HideCIS")
        End If
        Application.Goto Reference:="R6C3"
        Application.Goto Reference:="R2C3"
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Print_Buffers()
' Print_Buffers Macro
' Macro recorded 08/11/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideBuffers")
    Sheets("Buffers").Select
    Range("A3").Select
    With ActiveSheet.PageSetup
        .PrintTitleRows = "$3:$6"
        .CenterHeader = "&""Arial,Bold""&14Field and Buffer Entries"
        .TopMargin = Application.InchesToPoints(0.5)
        .Zoom = 90
    End With
    Range("A7:I46").Select
    ActiveSheet.PageSetup.PrintArea = "$A$7:$I$46"
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Application.Goto Reference:="R7C1"
    Range("A47").Select
    If (ActiveCell = "") Then
        Application.Goto Reference:="R7C1"
        Application.Goto Reference:="R2C1"
        Application.Run ("HideBuffers")
        Application.Run ("ProtectMyWorkbook")
        Exit Sub
    Else
        Range("A47:I86").Select
        ActiveSheet.PageSetup.PrintArea = "$A$47:$I$86"
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
        Application.Goto Reference:="R7C1"
        Application.Goto Reference:="R2C1"
    End If
Application.Run ("HideBuffers")
Application.Run ("ProtectMyWorkbook")
End Sub
Sub Print_AdjSolids()
' Print_AdjSolids Macro
' Macro recorded 08/11/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideCIS")
    Sheets("CIS").Select
    Range("u5").Select
    If (ActiveCell = 0) Then
        Application.Goto Reference:="R2C13"
        Application.Run ("HideCIS")
        Application.Run ("ProtectMyWorkbook")
        Exit Sub
    Else
        Application.Run ("UnProtectMyWorkbook")
        Application.Run ("UnHideAdjSolids")
        Sheets("AdjSolids").Select
        Range("A8").Select
        With ActiveSheet.PageSetup
            .CenterHeader = "&""Arial,Bold""&14Solids Application Rate Entries"
            .LeftMargin = Application.InchesToPoints(0.75)
            .RightMargin = Application.InchesToPoints(0.25)
            .TopMargin = Application.InchesToPoints(0.5)
            .Orientation = xlPortrait
            .Zoom = 90
        End With
        Range("A8:W54").Select
        ActiveSheet.PageSetup.PrintArea = "$A$8:$w$54"
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
        Application.Goto Reference:="R8C1"
        Range("A59").Select
        If (ActiveCell = "") Then
            Application.Goto Reference:="R2C1"
            Application.Goto Reference:="R8C1"
            Application.Run ("HideAdjSolids")
            Application.Run ("ProtectMyWorkbook")
            Exit Sub
        Else
            Range("A55:w101").Select
            ActiveSheet.PageSetup.PrintArea = "$A$55:$w$101"
            ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
            Application.Goto Reference:="R2C1"
            Application.Goto Reference:="R8C1"
        End If
    End If
    Application.Run ("HideAdjSolids")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Print_AdjEff()
' Print_AdjEff Macro
' Macro recorded 08/11/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideCIS")
    Sheets("CIS").Select
    Range("t5").Select
    If (ActiveCell = 0) Then
        Application.Goto Reference:="R2C13"
        Application.Run ("HideCIS")
        Application.Run ("ProtectMyWorkbook")
        Exit Sub
    Else
        Application.Run ("UnProtectMyWorkbook")
        Application.Run ("UnHideAdjEff")
        Sheets("AdjEff").Select
        Range("A8").Select
        With ActiveSheet.PageSetup
            .CenterHeader = "&""Arial,Bold""&14Effluent Application Rate Entries"
            .LeftMargin = Application.InchesToPoints(0.75)
            .RightMargin = Application.InchesToPoints(0.25)
            .TopMargin = Application.InchesToPoints(0.75)
            .Orientation = xlPortrait
            .Zoom = 90
        End With
        Range("A8:p53").Select
        ActiveSheet.PageSetup.PrintArea = "$A$8:$p$53"
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
        Application.Goto Reference:="R8C1"
        Range("A58").Select
        If (ActiveCell = "") Then
            Application.Goto Reference:="R2C1"
            Application.Goto Reference:="R8C1"
            Application.Run ("HideAdjEff")
            Application.Run ("ProtectMyWorkbook")
            Exit Sub
        Else
            Range("A54:p99").Select
            ActiveSheet.PageSetup.PrintArea = "$A$54:$p$99"
            ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
            Application.Goto Reference:="R2C1"
            Application.Goto Reference:="R8C1"
        End If
    End If
    Application.Run ("HideAdjEff")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Print_Entries()
' PrintEntries Macro
' Macro recorded 08/11/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideEntries")
    Sheets("Entries").Select
    Range("B1").Select
    Application.Run ("SetPrintEntryConfig")
    Range("B5").Select
        If (ActiveCell = "Dry Poultry") Then
            Range("A1").Select
            Range("A1:C50").Select
            ActiveSheet.PageSetup.PrintArea = "$A$1:$C$50"
            ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
        Else
            If (ActiveCell = "Biosolids") Then
               Range("A1").Select
               Range("A101:C130").Select
               ActiveSheet.PageSetup.PrintArea = "$A$101:$C$130"
               ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
            Else
                Range("A1").Select
                Range("A51:C99").Select
                ActiveSheet.PageSetup.PrintArea = "$A$51:$C$99"
                ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
            End If
        End If
    Range("A1").Select
    Application.Run ("HideEntries")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub PrintAllEntrySheets()
' PrintAllEntrySheets Macro
' Macro recorded 08/11/05 by jim.childers
    Application.Run ("SetPrintEntryConfig")
    Application.Run ("Print_Entries")
    Application.Run ("Print_Buffers")
    Application.Run ("Print_CIS")
    Application.Run ("Print_AdjSolids")
    Application.Run ("Print_AdjEff")
    Application.Run ("Print_AWC")
    Application.Run ("go_Welcome")
End Sub

