<Global.Microsoft.VisualBasic.CompilerServices.DesignerGenerated()> _
Partial Class Form1
    Inherits System.Windows.Forms.Form

    'Form overrides dispose to clean up the component list.
    <System.Diagnostics.DebuggerNonUserCode()> _
    Protected Overrides Sub Dispose(ByVal disposing As Boolean)
        Try
            If disposing AndAlso components IsNot Nothing Then
                components.Dispose()
            End If
        Finally
            MyBase.Dispose(disposing)
        End Try
    End Sub

    'Required by the Windows Form Designer
    Private components As System.ComponentModel.IContainer

    'NOTE: The following procedure is required by the Windows Form Designer
    'It can be modified using the Windows Form Designer.  
    'Do not modify it using the code editor.
    <System.Diagnostics.DebuggerStepThrough()> _
    Private Sub InitializeComponent()
        Me.GroupBox1 = New System.Windows.Forms.GroupBox()
        Me.lblEnterCalculation = New System.Windows.Forms.Label()
        Me.GroupBox2 = New System.Windows.Forms.GroupBox()
        Me.lblShowResult = New System.Windows.Forms.Label()
        Me.lblFirstNumber = New System.Windows.Forms.Label()
        Me.lblSecondNumber = New System.Windows.Forms.Label()
        Me.lblAnswer = New System.Windows.Forms.Label()
        Me.txtFirstNumber = New System.Windows.Forms.TextBox()
        Me.lblPlusSign = New System.Windows.Forms.Label()
        Me.txtSecondNumber = New System.Windows.Forms.TextBox()
        Me.txtAnswer = New System.Windows.Forms.TextBox()
        Me.btnCalculate = New System.Windows.Forms.Button()
        Me.GroupBox1.SuspendLayout()
        Me.GroupBox2.SuspendLayout()
        Me.SuspendLayout()
        '
        'GroupBox1
        '
        Me.GroupBox1.Controls.Add(Me.txtSecondNumber)
        Me.GroupBox1.Controls.Add(Me.lblPlusSign)
        Me.GroupBox1.Controls.Add(Me.txtFirstNumber)
        Me.GroupBox1.Controls.Add(Me.lblSecondNumber)
        Me.GroupBox1.Controls.Add(Me.lblFirstNumber)
        Me.GroupBox1.Controls.Add(Me.lblEnterCalculation)
        Me.GroupBox1.FlatStyle = System.Windows.Forms.FlatStyle.Flat
        Me.GroupBox1.Font = New System.Drawing.Font("Microsoft Sans Serif", 9.75!, System.Drawing.FontStyle.Regular, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.GroupBox1.Location = New System.Drawing.Point(12, 12)
        Me.GroupBox1.Name = "GroupBox1"
        Me.GroupBox1.RightToLeft = System.Windows.Forms.RightToLeft.No
        Me.GroupBox1.Size = New System.Drawing.Size(321, 128)
        Me.GroupBox1.TabIndex = 0
        Me.GroupBox1.TabStop = False
        Me.GroupBox1.Text = "GroupBox1"
        '
        'lblEnterCalculation
        '
        Me.lblEnterCalculation.BackColor = System.Drawing.Color.DarkRed
        Me.lblEnterCalculation.Font = New System.Drawing.Font("Microsoft Sans Serif", 12.0!, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.lblEnterCalculation.ForeColor = System.Drawing.Color.Snow
        Me.lblEnterCalculation.Location = New System.Drawing.Point(6, 0)
        Me.lblEnterCalculation.Name = "lblEnterCalculation"
        Me.lblEnterCalculation.Size = New System.Drawing.Size(315, 33)
        Me.lblEnterCalculation.TabIndex = 0
        Me.lblEnterCalculation.Text = "Enter calculation"
        Me.lblEnterCalculation.TextAlign = System.Drawing.ContentAlignment.MiddleCenter
        '
        'GroupBox2
        '
        Me.GroupBox2.Controls.Add(Me.txtAnswer)
        Me.GroupBox2.Controls.Add(Me.lblAnswer)
        Me.GroupBox2.Controls.Add(Me.lblShowResult)
        Me.GroupBox2.Font = New System.Drawing.Font("Microsoft Sans Serif", 9.75!, System.Drawing.FontStyle.Regular, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.GroupBox2.Location = New System.Drawing.Point(12, 208)
        Me.GroupBox2.Name = "GroupBox2"
        Me.GroupBox2.Size = New System.Drawing.Size(321, 81)
        Me.GroupBox2.TabIndex = 1
        Me.GroupBox2.TabStop = False
        Me.GroupBox2.Text = "GroupBox2"
        '
        'lblShowResult
        '
        Me.lblShowResult.BackColor = System.Drawing.Color.DarkRed
        Me.lblShowResult.Font = New System.Drawing.Font("Microsoft Sans Serif", 12.0!, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.lblShowResult.ForeColor = System.Drawing.Color.Snow
        Me.lblShowResult.Location = New System.Drawing.Point(6, 0)
        Me.lblShowResult.Name = "lblShowResult"
        Me.lblShowResult.Size = New System.Drawing.Size(315, 33)
        Me.lblShowResult.TabIndex = 1
        Me.lblShowResult.Text = "Show result"
        Me.lblShowResult.TextAlign = System.Drawing.ContentAlignment.MiddleCenter
        '
        'lblFirstNumber
        '
        Me.lblFirstNumber.AutoSize = True
        Me.lblFirstNumber.Font = New System.Drawing.Font("Microsoft Sans Serif", 12.0!, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.lblFirstNumber.Location = New System.Drawing.Point(35, 54)
        Me.lblFirstNumber.Name = "lblFirstNumber"
        Me.lblFirstNumber.RightToLeft = System.Windows.Forms.RightToLeft.No
        Me.lblFirstNumber.Size = New System.Drawing.Size(145, 20)
        Me.lblFirstNumber.TabIndex = 1
        Me.lblFirstNumber.Text = "First number ==>"
        '
        'lblSecondNumber
        '
        Me.lblSecondNumber.AutoSize = True
        Me.lblSecondNumber.Font = New System.Drawing.Font("Microsoft Sans Serif", 12.0!, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.lblSecondNumber.Location = New System.Drawing.Point(11, 85)
        Me.lblSecondNumber.Name = "lblSecondNumber"
        Me.lblSecondNumber.RightToLeft = System.Windows.Forms.RightToLeft.No
        Me.lblSecondNumber.Size = New System.Drawing.Size(170, 20)
        Me.lblSecondNumber.TabIndex = 2
        Me.lblSecondNumber.Text = "Second number ==>"
        '
        'lblAnswer
        '
        Me.lblAnswer.AutoSize = True
        Me.lblAnswer.Font = New System.Drawing.Font("Microsoft Sans Serif", 12.0!, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.lblAnswer.Location = New System.Drawing.Point(77, 45)
        Me.lblAnswer.Name = "lblAnswer"
        Me.lblAnswer.RightToLeft = System.Windows.Forms.RightToLeft.No
        Me.lblAnswer.Size = New System.Drawing.Size(103, 20)
        Me.lblAnswer.TabIndex = 3
        Me.lblAnswer.Text = "Answer ==>"
        '
        'txtFirstNumber
        '
        Me.txtFirstNumber.Font = New System.Drawing.Font("Microsoft Sans Serif", 12.0!, System.Drawing.FontStyle.Regular, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.txtFirstNumber.Location = New System.Drawing.Point(186, 51)
        Me.txtFirstNumber.Name = "txtFirstNumber"
        Me.txtFirstNumber.Size = New System.Drawing.Size(100, 26)
        Me.txtFirstNumber.TabIndex = 3
        '
        'lblPlusSign
        '
        Me.lblPlusSign.AutoSize = True
        Me.lblPlusSign.Font = New System.Drawing.Font("Microsoft Sans Serif", 12.0!, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.lblPlusSign.Location = New System.Drawing.Point(292, 54)
        Me.lblPlusSign.Name = "lblPlusSign"
        Me.lblPlusSign.RightToLeft = System.Windows.Forms.RightToLeft.No
        Me.lblPlusSign.Size = New System.Drawing.Size(19, 20)
        Me.lblPlusSign.TabIndex = 4
        Me.lblPlusSign.Text = "+"
        '
        'txtSecondNumber
        '
        Me.txtSecondNumber.Font = New System.Drawing.Font("Microsoft Sans Serif", 12.0!, System.Drawing.FontStyle.Regular, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.txtSecondNumber.Location = New System.Drawing.Point(186, 83)
        Me.txtSecondNumber.Name = "txtSecondNumber"
        Me.txtSecondNumber.Size = New System.Drawing.Size(100, 26)
        Me.txtSecondNumber.TabIndex = 5
        '
        'txtAnswer
        '
        Me.txtAnswer.BackColor = System.Drawing.SystemColors.MenuBar
        Me.txtAnswer.BorderStyle = System.Windows.Forms.BorderStyle.FixedSingle
        Me.txtAnswer.Font = New System.Drawing.Font("Microsoft Sans Serif", 12.0!, System.Drawing.FontStyle.Regular, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.txtAnswer.Location = New System.Drawing.Point(186, 42)
        Me.txtAnswer.Name = "txtAnswer"
        Me.txtAnswer.Size = New System.Drawing.Size(100, 26)
        Me.txtAnswer.TabIndex = 6
        '
        'btnCalculate
        '
        Me.btnCalculate.BackColor = System.Drawing.SystemColors.ButtonFace
        Me.btnCalculate.Font = New System.Drawing.Font("Microsoft Sans Serif", 9.0!, System.Drawing.FontStyle.Regular, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.btnCalculate.Location = New System.Drawing.Point(130, 159)
        Me.btnCalculate.Name = "btnCalculate"
        Me.btnCalculate.Size = New System.Drawing.Size(88, 24)
        Me.btnCalculate.TabIndex = 2
        Me.btnCalculate.Text = "Calculate"
        Me.btnCalculate.UseVisualStyleBackColor = False
        '
        'Form1
        '
        Me.AutoScaleDimensions = New System.Drawing.SizeF(6.0!, 13.0!)
        Me.AutoScaleMode = System.Windows.Forms.AutoScaleMode.Font
        Me.ClientSize = New System.Drawing.Size(345, 313)
        Me.Controls.Add(Me.btnCalculate)
        Me.Controls.Add(Me.GroupBox2)
        Me.Controls.Add(Me.GroupBox1)
        Me.Name = "Form1"
        Me.StartPosition = System.Windows.Forms.FormStartPosition.CenterScreen
        Me.Text = "Primitive calculator"
        Me.GroupBox1.ResumeLayout(False)
        Me.GroupBox1.PerformLayout()
        Me.GroupBox2.ResumeLayout(False)
        Me.GroupBox2.PerformLayout()
        Me.ResumeLayout(False)

    End Sub

    Friend WithEvents GroupBox1 As GroupBox
    Friend WithEvents GroupBox2 As GroupBox
    Friend WithEvents lblEnterCalculation As Label
    Friend WithEvents txtSecondNumber As TextBox
    Friend WithEvents lblPlusSign As Label
    Friend WithEvents txtFirstNumber As TextBox
    Friend WithEvents lblSecondNumber As Label
    Friend WithEvents lblFirstNumber As Label
    Friend WithEvents txtAnswer As TextBox
    Friend WithEvents lblAnswer As Label
    Friend WithEvents lblShowResult As Label
    Friend WithEvents btnCalculate As Button
End Class
